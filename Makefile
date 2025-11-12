run:
	python3 -m src.autofund

build:
	docker build -t catfee-autofund .

start:
	docker run -d --name catfee-autofund --env-file .env --restart unless-stopped catfee-autofund

logs:
	docker logs -f catfee-autofund

