
deps:
	sudo apt install python3-poetry
	poetry install
	poetry run ansible-galaxy install -r requirements.yml
run:
	poetry run ansible-playbook --ask-become-pass main.yml -i hosts.yml
lint:
	poetry run ansible-lint --fix main.yml roles
