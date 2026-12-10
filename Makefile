publish:
	uv run python freeze.py
	uv run ghp-import -m "Update site" build
	git push -f origin gh-pages:main
	git push origin write:write

dev_server:
	FLASK_DEBUG=true FLASK_ENV=development uv run flask run -p 5100
