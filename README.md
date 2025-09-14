# movie_finder_api
An API that helps you find the movie of your choice

# Movie Finder API
A backend API for searching movies via the OMDb API and managing a list of favorite movies in a MongoDB database. This API also supports user ratings and image uploads for favorite movies using Cloudinary.

## How to Run Your Project
### Prerequisites
You need to have Python 3.8+ and Pip installed.

1. Setup Your Environment
First, clone the repository and navigate to the project directory. It's highly recommended to use a virtual environment to manage dependencies.

```bash
# Create a virtual environment
python -m venv venv

# Activate the virtual environment
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate
```

2. Install Dependencies

Install all required Python packages from the requirements.txt file.

```bash
pip install -r requirements.txt
```

3. Configure Environment Variables

Create a .env file in your project's root directory and add the following variables. Replace the placeholder values with your actual keys and URIs.

```env
MONGO_URI="your_mongodb_atlas_connection_string"
OMDB_API_KEY="your_omdb_api_key"
CLOUD_NAME="your_cloudinary_cloud_name"
API_KEY="your_cloudinary_api_key"
API_SECRET="your_cloudinary_api_secret"
```

4. Run the API

Once your environment is set up and configured, you can start the FastAPI server using fastapi dev at the terminal. The API will be accessible at http://127.0.0.1:8000.

```bash
fastapi dev
```

## Example Requests and Responses
### 1. Search for Movie Details (GET /movies/{title})

This endpoint fetches movie data from the OMDb API.

**Endpoint:** `/movies/{title}`

**Method:** `GET`

**Example Request:**
```bash
curl "http://127.0.0.1:8000/movies/Inception"
```

**Example Response:**
```json
{
  "title": "Inception",
  "year": "2010",
  "genre": "Action, Adventure, Sci-Fi, Thriller",
  "imdbID": "tt1375666",
  "user_ratings": null
}
```

---

### 2. Add a Favorite Movie (POST /favorites)

This endpoint saves a movie to your database with a user rating and an uploaded image. It requires a multipart/form-data request.

**Endpoint:** `/favorites`

**Method:** `POST`

**Request Body (Form Data):**

| Key          | Type   | Description                  |
|--------------|--------|------------------------------|
| title        | string | The movie's title.           |
| year         | string | The year of release.         |
| genre        | string | The movie's genre(s).        |
| imdbID       | string | The unique IMDb identifier.  |
| user_ratings | float  | Your rating from 0 to 10.    |
| movie_poster | file   | The image file for the poster.|

**Example Response:**
```json
{
  "message": "Movie added to favorites!",
  "id": "60d0fe4f738a9d8c9a3a1234"
}
```

---

### 3. List All Favorite Movies (GET /favorites)

This endpoint retrieves a list of all movies saved in your database.

**Endpoint:** `/favorites`

**Method:** `GET`

**Example Request:**
```bash
curl "http://127.0.0.1:8000/favorites"
```

**Example Response:**
```json
{
  "favorites": [
    {
      "title": "Inception",
      "year": "2010",
      "genre": "Action, Adventure, Sci-Fi, Thriller",
      "imdbID": "tt1375666",
      "user_ratings": 9.0,
      "movie_poster_url": "https://res.cloudinary.com/your_cloud/image/upload/v1234567890/movie_poster.jpg",
      "id": "60d0fe4f738a9d8c9a3a1234"
    },
    {
      "title": "Merlin",
      "year": "2008–2012",
      "genre": "Adventure, Drama, Fantasy",
      "imdbID": "tt1199099",
      "user_ratings": 7.9,
      "movie_poster_url": "https://res.cloudinary.com/your_cloud/image/upload/v1234567890/merlin.jpg",
      "id": "60d0fe4f738a9d8c9a3a5678"
    }
  ]
}
```
## Preview of API
<img width="772" height="569" alt="image" src="https://github.com/user-attachments/assets/d0e4de57-5fa8-47ff-8694-6adcd9cbeee5" />

## Preview of Movie search
<img width="929" height="587" alt="image" src="https://github.com/user-attachments/assets/743b893e-4b6c-4b17-b0dc-02af933eb974" />

## Preview of getting favourite movie 
<img width="1060" height="600" alt="image" src="https://github.com/user-attachments/assets/9a19de94-5251-4bb8-a7b9-a81a2aa7847f" />

## Preview of adding to favourite movies
<img width="1284" height="580" alt="image" src="https://github.com/user-attachments/assets/bd159123-ac54-4635-a90d-bfca347897c1" />


## -------  ------- THANK YOU ------------ ----------





