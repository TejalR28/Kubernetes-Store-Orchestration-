from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
import subprocess

app = FastAPI(title="Kubernetes Store Orchestrator")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


def run_command(command: list):
    try:
        result = subprocess.run(
            command,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True,
            timeout=5  # 👈 critical fix
        )
        return result.stdout.strip()
    except subprocess.TimeoutExpired:
        return ""
    except:
        return ""


@app.get("/")
def home():
    return {"message": "Store Orchestrator Running 🚀"}


# ✅ CREATE STORE
@app.post("/create-store/{store_name}")
def create_store(store_name: str, engine: str = "woocommerce"):

    # Check if namespace exists
    existing = run_command(["kubectl", "get", "namespace", store_name])
    if store_name in existing:
        raise HTTPException(status_code=400, detail="Store already exists")

    if engine == "woocommerce":
        subprocess.Popen([
            "helm", "install", store_name,
            "bitnami/wordpress",
            "--namespace", store_name,
            "--create-namespace"
        ])
    elif engine == "medusa":
        return {"message": "Medusa stub created"}
    else:
        raise HTTPException(status_code=400, detail="Invalid engine")

    return {"message": "Provisioning started"}


# ✅ LIST STORES (STABLE VERSION)
@app.get("/list-stores")
def list_stores():

    namespaces_output = run_command([
        "kubectl", "get", "namespaces",
        "-o", "jsonpath={.items[*].metadata.name}"
    ])

    namespaces = namespaces_output.split()

    system_namespaces = [
        "default",
        "kube-system",
        "kube-public",
        "kube-node-lease"
    ]

    store_namespaces = [
        ns for ns in namespaces
        if ns not in system_namespaces
    ]

    result = {}

    for ns in store_namespaces:

        pod_output = run_command([
            "kubectl", "get", "pods",
            "-n", ns
        ])

        if "Running" in pod_output:
            status = "Ready"
        elif pod_output == "":
            status = "Provisioning"
        else:
            status = "Provisioning"

        creation_time = run_command([
            "kubectl", "get", "namespace", ns,
            "-o", "jsonpath={.metadata.creationTimestamp}"
        ])

        node_port = run_command([
        "kubectl", "get", "svc",
        f"{ns}-wordpress",
        "-n", ns,
        "-o", "jsonpath={.spec.ports[0].nodePort}"
        ])

        result[ns] = {
        "engine": "woocommerce",
        "status": status,
        "created_at": creation_time,
        "node_port": node_port
         }

    return result



# ✅ DELETE STORE
@app.delete("/delete-store/{store_name}")
def delete_store(store_name: str):

    subprocess.Popen([
        "helm", "uninstall", store_name,
        "-n", store_name
    ])

    subprocess.Popen([
        "kubectl", "delete", "namespace", store_name
    ])

    return {"message": "Store deletion started"}
