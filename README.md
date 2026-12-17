# React - Fast Api - Template

Template to use when Webfrontends are needed.

Frontend written in Javascript - React

Backend is a Python Fast API Application.

Backend includes an example for use with a SQLite database.  
It has to be created with `backend/app/src/create_database.py`.  
This creates a local database in `backend/app/data_init/<dbname>.db.local` which then gets copied into the staging/deploy machine and mounted as a volume in the docker.  
If the database structure needs to be changed, it is necessary to remove the database on the staging/deploy machines as they are persistent and do not get overwritten after the first copying.  
It will be located in `/srv/<project-name>/`.
