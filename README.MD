This project is more of a test assignment than a real project, I just wanted to try writing something similar.


The principles of SOLID and DRY are implemented here, and asynchronous operation of all modules is implemented, of course, in addition to Celery.


Launching the application is extremely simple, either through docker-compose, or if on a local machine, then through main, and launching Celery Worker in a separate process. Before running, create a .env file in the root of the project and fill in the environment variables using the example from .env_exemple