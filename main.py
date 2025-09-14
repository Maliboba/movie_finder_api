from fastapi import FastAPI, HTTPException, status, Form, UploadFile, File
from typing import Optional
from pydantic import BaseModel, Field
import httpx
import os
from bson.objectid import ObjectId
import cloudinary
import cloudinary.uploader
from typing import Annotated
from db import movies_collection
from utils import replace_mongo_id

# Retrieving the API key from environment 
OMDB_API_KEY = os.getenv("OMDB_API_KEY")

# Configuring cloudinary with .env for image handling
cloudinary.config(
    cloud_name=os.getenv("CLOUD_NAME"),
    api_key=os.getenv("API_KEY"),
    api_secret=os.getenv("API_SECRET")
)

# Metatags for structuring the API documentation
tags_metadata = [
    {
        "name": "Home",
        "description": "General API information.",
    },
    {
        "name": "Movies",
        "description": "Endpoints for searching movies.",
    },
    {
        "name": "Favorites",
        "description": "Endpoints for managing a list of favorite movies.",
    },
]

# Pydantic Model for a single movie
class MovieModel(BaseModel):
    title: str = Field(..., description="The movie's title.")
    year: str = Field(..., description="The year the movie was released.")
    genre: str = Field(..., description="The genres of the movie.")
    imdbID: str = Field(..., description="The unique IMDb identifier for the movie.")
    user_ratings: Optional[float] = Field(None, ge=0, le=10, description="User rating from 0 to 10")
    
    # Configuration to work with MongoDB's _id field
    class Config:
        json_encoders = {ObjectId: str}
        populate_by_name = True
        json_schema_extra = {
            "example": {
                "title": "Inception",
                "year": "2010-2014",
                "genre": "Action, Sci-Fi",
                "imdbID": "tt1375666",
                "user_ratings": 9.0
            }
        }

# Initializing the FastAPI application with the tags
app = FastAPI(
    title="Movie Finder API",
    description="An API for finding and saving favorite movies.",
    openapi_tags=tags_metadata
)

# fetching data from OMDb API
async def get_movie_from_omdb(title: str) -> Optional[dict]:
    try:
        async with httpx.AsyncClient(base_url="https://www.omdbapi.com/") as client:
            response = await client.get("/", params={"apikey": OMDB_API_KEY, "t": title})
            response.raise_for_status()
            data = response.json()
            if data.get("Response") == "True":
                return data
            return None
    except httpx.RequestError as e:
        print(f"OMDb API request failed: {e}")
        return None


# Endpoints for home
@app.get("/", tags=["Home"])
async def get_home():
    return {"message": "Hallo, willkommen bei der Movie Finder API!"}

# Getting details from OMDB, with movie titles
@app.get("/movies/{title}", tags=["Movies"], response_model=MovieModel)
async def get_movie_details(title: str):
    omdb_data = await get_movie_from_omdb(title)
    if not omdb_data:
        raise HTTPException(status_code=404, detail="Movie not found.")

    try:
        movie_data = MovieModel(
            title=omdb_data["Title"],
            year=(omdb_data["Year"]),
            genre=omdb_data["Genre"],
            imdbID=omdb_data["imdbID"],
        )
        return movie_data
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error processing OMDb data: {e}")

# Adding to favorite movies
@app.post("/favorites", tags=["Favorites"], status_code=status.HTTP_201_CREATED)
async def add_favorite_movie(
    title: Annotated[str, Form()],
    year: Annotated[str, Form()],
    genre: Annotated[str, Form()],
    imdbID: Annotated[str, Form()],
    user_ratings: Annotated[Optional[float], Form()],
    movie_poster: Annotated[UploadFile, File()]
):
    if user_ratings is None:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="A user_ratings value is required to add a movie to favorites."
        )
    
    existing_movie = movies_collection.find_one({"imdbID": imdbID})
    if existing_movie:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT, 
            detail="This movie is already in your favorites."
        )

    try:
        upload_result = cloudinary.uploader.upload(movie_poster.file)
        image_url = upload_result["secure_url"]
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, 
            detail=f"Image upload failed: {e}"
        )

    movie_dict = {
        "title": title,
        "year": year,
        "genre": genre,
        "imdbID": imdbID,
        "user_ratings": user_ratings,
        "movie_poster_url": image_url
    }
    
    result = movies_collection.insert_one(movie_dict)

    return {"message": "Movie added to favorites!", "id": str(result.inserted_id)}


# Getting all favorites movies
@app.get("/favorites", tags=["Favorites"])
async def get_all_favorites():
    
    favorites_cursor = movies_collection.find({})

    favorites_list = [replace_mongo_id(doc) for doc in favorites_cursor]

    return {"favorites": favorites_list}