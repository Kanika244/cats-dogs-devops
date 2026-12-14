# Cats vs Dogs (DevOps ETE)

Local run:
    cd vote && pip install -r requirements.txt && python app.py   # http://localhost:5000

Docker:
    docker build -t <user>/catsdogs:v1 vote/
    docker run -p 5000:5000 <user>/catsdogs:v1

Before pushing: replace <DOCKERHUB_USERNAME> in k8s/deployment.yaml and <your-id> in monitoring/am-values.yaml.
