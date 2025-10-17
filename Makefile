# Run server
run:
	uv run python manage.py runserver

# Run tests
test:
	uv run python manage.py test

# Make migrations
migrations:
	uv run python manage.py makemigrations

# Apply migrations
migrate:
	uv run python manage.py migrate

# Start a new app
startapp:
ifndef name
	$(error name is undefined. Usage: make startapp name=<app_name>)
endif
	uv run python manage.py startapp $(name)
