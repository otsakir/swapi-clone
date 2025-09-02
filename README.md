This is a clone of the online SWAPI service written in Django/DRF as a POC. You can find the original service running at
https://swapi.info/. Make sure you have a working version of python 3 before moving forward.

## Installation

Clone this repository and set up a virtual environment in the repo root directory.

    cd swapi-clone/
    python -m venv .venv
    source ./.venv/bin/activate

Install all pip dependencies:

    pip install -r requirements.txt

## Running

A sample sqlite database with all SWAPI data already include in this repository. Go ahead and start the django server.
Make sure that port 8000 is available on your localhost network interface.

    ./manage.py runserver

Alternatively, you can remove the sample database and create a new one by running migrations and fetching SW data:

    rm db.sqlite3
    ./manage.py migrate
    ./manage.py runserver

Next, trigger data fetching from https://swapi.info/. You'll get a report on the number of items imported.

    curl -X POST http://localhost:8000/api/admin/swapi

    {"films":6,"characters":82,"starships":36}

## API

Three models have been cloned. `Characters` (aka people), `Films` and `Starships`. The data of these models are read-only.
The voting system on top allows write operations. Also, Swagger docs and sandbox are bundled in. You can get a good 
overview of the API by browsing to http://localhost:8000/api/schema/docs/. Note, the api is public and user agnostic. No 
authentication is implemented or needed.

### films

Get all available films with paging

    ### `GET /api/films`
    curl http://localhost/api/films 

Get a single film

    ### `GET /api/films/1`
    curl http://localhost:8000/api/films/1

Post a vote on a film (rating 1-5)

    ### `POST /api/films/1/votes/`
    curl -X POST -H 'Content-Type: application/json' -d '{"rating":3}'  http://localhost:8000/api/films/1/votes/

List votes of a film with paging

    ### `GET /api/films/1/votes/`
    curl http://localhost:8000/api/films/1/votes/

Delete a vote from a film

    ### `DELETE /api/films/1/votes/1/`
    curl -X DELETE http://localhost:8000/api/films/1/votes/1/
    

### characters and starships

The same set of endpoints is implemented for `characters` and `starships`. 

### data reset

To clear the database and fetch source SWAPI data again:

    ### `POST /api/admin/swapi`
    http://localhost:8000/api/admin/swapi

Note, the update is considered an atomic operation.  


## Testing and code coverage

To run the testsuite, first make sure you've activated the virtual environment. Then cd into swclones (project root)
and run `pytest`

    swapi-clone/swclones $ pytest

To also get a code coverage report in `.coverage`:

    swapi-clone/swclones $ pytest --cov=.

Here follows a recent code coverage report:

    Name                                  Stmts   Miss  Cover
    ---------------------------------------------------------
    api/__init__.py                           0      0   100%
    api/admin.py                              5      0   100%
    api/apps.py                               4      0   100%
    api/migrations/0001_initial.py            7      0   100%
    api/migrations/__init__.py                0      0   100%
    api/models.py                            56      0   100%
    api/serializers/__init__.py               0      0   100%
    api/serializers/restapi.py               30      1    97%
    api/serializers/swapi.py                 69      3    96%
    api/services.py                          90     18    80%
    api/tests/conftest.py                    26      0   100%
    api/tests/test_characters_api.py         32      0   100%
    api/tests/test_films_api.py              32      0   100%
    api/tests/test_importer.py               40      0   100%
    api/tests/test_starships_api.py          32      0   100%
    api/tests/test_swapi_serializers.py      16      0   100%
    api/urls.py                              15      0   100%
    api/views.py                             71     21    70%
    manage.py                                11     11     0%
    swclones/__init__.py                      0      0   100%
    swclones/asgi.py                          4      4     0%
    swclones/settings.py                     20      0   100%
    swclones/urls.py                          3      0   100%
    swclones/wsgi.py                          4      4     0%
    ---------------------------------------------------------
    TOTAL                                   567     62    89%



    





