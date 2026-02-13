# 🚀 Kubernetes Store Orchestration Platform

> **A production-ready, Kubernetes-native platform for deploying and managing isolated ecommerce stores at scale**

[![Kubernetes](https://img.shields.io/badge/Kubernetes-326CE5?style=flat&logo=kubernetes&logoColor=white)](https://kubernetes.io/)
[![Helm](https://img.shields.io/badge/Helm-0F1689?style=flat&logo=helm&logoColor=white)](https://helm.sh/)
[![FastAPI](https://img.shields.io/badge/FastAPI-009688?style=flat&logo=fastapi&logoColor=white)](https://fastapi.tiangolo.com/)
[![WooCommerce](https://img.shields.io/badge/WooCommerce-96588A?style=flat&logo=woocommerce&logoColor=white)](https://woocommerce.com/)

---

## 📋 Table of Contents

- [Overview](#-overview)
- [Key Features](#-key-features)
- [Architecture](#architecture)
- [Technology Stack](#technology-stack)
- [Quick Start](#-quick-start)
- [Usage Guide](#-usage-guide)
- [API Documentation](#-api-documentation)
- [Demo video](#-demo-video)
---

## 🎯 Overview

This project implements a **Kubernetes-native multi-store provisioning platform** that enables rapid deployment of fully isolated ecommerce stores. Each store runs in its own Kubernetes namespace with dedicated resources, independent databases, and complete lifecycle management.

### Problem Statement

Organizations managing multiple ecommerce stores face significant challenges:
- **Manual infrastructure management** - Setting up servers, databases, and web servers for each store
- **Resource inefficiency** - Running separate VMs for each store is costly
- **Isolation issues** - Shared infrastructure creates security and performance risks
- **Scaling complexity** - Adding new stores requires significant DevOps effort

### Solution

A Kubernetes-based orchestration platform that:
- ✅ **Automates store provisioning** - Deploy a new store in under 5 minutes
- ✅ **Ensures complete isolation** - Each store in its own namespace with dedicated resources
- ✅ **Scales effortlessly** - Kubernetes handles pod scheduling and resource allocation
- ✅ **Provides clean lifecycle management** - Create, monitor, and delete stores with zero orphaned resources

---

## ✨ Key Features

### 🏪 Multi-Store Provisioning
- **Independent lifecycle** - Each store has its own deployment, service, and database
- **Namespace isolation** - Complete resource and security isolation per store

### 📊 Real-Time Status Tracking
- **Dynamic state derivation** - Status computed from Kubernetes cluster state
- **No in-memory state** - Crash-safe and stateless orchestrator
- **Status indicators**: `Provisioning`, `Ready`, `Failed`

### 🗑️ Clean Teardown
- **Complete resource cleanup** - Helm uninstall + namespace deletion
- **No orphaned resources** - PVCs, Secrets, Services all removed
- **Idempotent operations** - Safe to retry failed deletions

### 🔌 Engine Abstraction
- **WooCommerce** - Fully implemented with WordPress + MariaDB
- **MedusaJS** - Architecture in place, ready for implementation
- **Extensible** - Easy to add new ecommerce engines

---

## Architecture

```
┌──────────────────────────────────────────────────────────┐
│                     User Interface                       │
│                   (HTML Dashboard)                       │
└──────────────────────┬───────────────────────────────────┘
                       │ HTTP/REST API
┌──────────────────────▼───────────────────────────────────┐
│                FastAPI Orchestrator                      │
│  • Store creation/deletion logic                         │
│  • Kubernetes API client                                 │
│  • Helm chart deployment                                 │
│  • Status tracking & validation                          │
└──────────────────────┬───────────────────────────────────┘
                       │ subprocess.run()
┌──────────────────────▼───────────────────────────────────┐
│                    Helm Charts                           │
│  • Bitnami WordPress chart                               │
│  • Custom values per store                               │
│  • Resource limits & PVCs                                │
└──────────────────────┬───────────────────────────────────┘
                       │ kubectl apply
┌──────────────────────▼───────────────────────────────────┐
│              Kubernetes Cluster (Minikube)               │
│                                                          │
│  ┌────────────────────────────────────────────────────┐  │
│  │  Namespace: store1                                 │  │
│  │  ┌─────────────────┐                               │  │
│  │  │  WordPress Pod  │                               │  │
│  │  │  + WooCommerce  │                               │  │
│  │  └────────┬────────┘                               │  │
│  │           │                                        │  │
│  │  ┌────────▼────────┐                               │  │
│  │  │    Service      │                               │  │
│  │  └─────────────────┘                               │  │
│  └────────────────────────────────────────────────────┘  │
│                                                          │
│  ┌────────────────────────────────────────────────────┐  │
│  │  Namespace: store2                                 │  │
│  │  (Same structure)                                  │  │
│  └────────────────────────────────────────────────────┘  │
└──────────────────────────────────────────────────────────┘
```

### Design Decisions

#### 1️⃣ **Namespace-Per-Store Isolation**

Each store is deployed in its own Kubernetes namespace (`store1`, `store2`, etc.)

**Benefits:**
- **Resource boundaries** - Set `ResourceQuotas` per namespace
- **Network policies** - Control traffic between stores
- **RBAC** - Grant store-specific access without cluster-wide permissions
- **Clean deletion** - Removing namespace removes all resources
- **Monitoring** - Aggregate metrics by namespace

#### 2️⃣ **Kubernetes as Source of Truth**

Store state is derived dynamically from the cluster, not stored in memory.

**Implementation:**
- Query namespaces via `kubectl get ns`
- Check pod status via `kubectl get pods -n <store>`
- No database or cache required

**Benefits:**
- **Crash-safe** - Orchestrator can restart without state loss
- **Always accurate** - State reflects actual cluster state
- **Idempotent** - Operations can be safely retried

#### 3️⃣ **Helm-Based Deployment**

Uses official Bitnami WordPress charts for reliable, tested deployments.

**Benefits:**
- **Battle-tested** - Bitnami charts are production-grade
- **Repeatable** - Same chart works locally and in production

**Alternative considered:** Custom Kubernetes manifests would require more maintenance and testing.

---

## Technology Stack

| Component | Technology | Purpose |
|-----------|-----------|---------|
| **Orchestration** | Kubernetes (Minikube) | Container orchestration & resource management |
| **Package Management** | Helm 3 | Application deployment & lifecycle |
| **Backend API** | FastAPI | REST API for store operations |
| **Ecommerce Engine** | WooCommerce (WordPress) | Fully-featured ecommerce platform |
| **Frontend** | HTML/CSS/JavaScript | Simple dashboard UI |
| **Container Runtime** | Docker Desktop | Container execution |

**Dependencies:**
- Python 3.10+
- kubectl 1.24+
- Helm 3.8+
- Minikube 1.25+
- Docker Desktop 20.10+

---

## 🚀 Quick Start

### Prerequisites

Install the following on your local machine:

1. **Docker Desktop** - [Download](https://www.docker.com/products/docker-desktop)
2. **Minikube** - [Installation Guide](https://minikube.sigs.k8s.io/docs/start/)
3. **kubectl** - [Installation Guide](https://kubernetes.io/docs/tasks/tools/)
4. **Helm** - [Installation Guide](https://helm.sh/docs/intro/install/)
5. **Python 3.10+** - [Download](https://www.python.org/downloads/)

Verify installations:
```bash
docker --version          # Docker version 20.10+
minikube version          # minikube version v1.25+
kubectl version --client  # Client Version v1.24+
helm version              # Version: v3.8+
python --version          # Python 3.10+
```

### Step 1: Start Kubernetes Cluster

```bash
# Start Minikube with Docker driver
minikube start --driver=docker --cpus=4 --memory=8192

# Verify cluster is running
kubectl get nodes
```

**Expected output:**
```
NAME       STATUS   ROLES           AGE   VERSION
minikube   Ready    control-plane   1m    v1.24.0
```

### Step 2: Add Helm Repository

```bash
# Add Bitnami chart repository
helm repo add bitnami https://charts.bitnami.com/bitnami

# Update repositories
helm repo update
```
![docker](assets/docker.png)


### Step 3: Set Up Backend

```bash
# Clone repository (or navigate to project directory)
cd store-orchestrator

# Install Python dependencies
pip install fastapi uvicorn python-multipart

# Start FastAPI server
uvicorn main:app --reload
```

**Server will start at:** `http://127.0.0.1:8000`

**View API docs at:** `http://127.0.0.1:8000/docs`

### Step 4: Open Dashboard

Open `dashboard.html` in your web browser

![dashboard](assets/dashboard.png)

**You're ready to create stores!** 🎉

---

## 📖 Usage Guide

### Creating a Store

1. **Enter store name** (e.g., `my-shop`)
   - Lowercase letters, numbers, and hyphens only
   - Must be a valid Kubernetes namespace name

2. **Select engine** - Choose `WooCommerce`

3. **Click "Create Store"**

4. **Wait for status** - Store will show `Provisioning`, then `Ready` (3-5 minutes)

**What happens behind the scenes:**
```bash
# Orchestrator runs these commands
kubectl create namespace my-shop
helm install my-shop bitnami/wordpress --namespace my-shop \
  --set service.type=LoadBalancer \
  --set mariadb.primary.persistence.size=10Gi
```

**Verify in terminal:**
```bash
# Check namespace
kubectl get namespace my-shop

# Check pods
kubectl get pods -n my-shop

```

### Accessing Your Store

Because Minikube uses the Docker driver, NodePort services aren't directly accessible. Use Minikube's service tunnel:

```bash
minikube service my-shop-wordpress -n my-shop
```

This command will:
- Open your default browser
- Display the WooCommerce storefront

**Access WordPress admin:**
- URL: `http://<store-url>/wp-admin`
- Default credentials are in Kubernetes secrets:

```bash
# Get WordPress credentials
kubectl get secret my-shop-wordpress -n my-shop -o jsonpath='{.data.wordpress-password}' | base64 -d
echo
```
![store1](assets/store1.png)

**View all stores:**
```bash
kubectl get namespaces | grep -v kube
```

### Deleting a Store

1. **Click "Delete" button** next to the store in dashboard

2. **Confirm deletion**

3. **Verify cleanup:**
```bash
# Namespace should be gone
kubectl get namespace my-shop
# Error: namespace "my-shop" not found
```

**What gets deleted:**
- ✅ Namespace
- ✅ Deployment
- ✅ Service (LoadBalancer)
- ✅ PersistentVolumeClaim (database storage)
- ✅ Secrets (database credentials)
- ✅ ConfigMaps


## 🔌 API Documentation

The FastAPI orchestrator exposes the following endpoints:

![Endpoints](assets/endpoints.png)

### `POST /create-store/{store_name}`

Create a new store.

![post](assets/post.png)

**Errors:**
- `400` - Invalid store name or duplicate store
- `500` - Kubernetes or Helm deployment failed

---

### `GET /list-stores`

List all stores and their status.

![list](assets/list.png)

**Status values:**
- `Provisioning` - Store is being created
- `Ready` - Store is operational
- `Failed` - Deployment failed

---

### `DELETE /delete-store/{store_name}`

Delete an existing store.

![delete](assets/delete.png)


**Errors:**
- `404` - Store not found
- `500` - Deletion failed

---

### Interactive API Docs

FastAPI provides automatic interactive documentation:

**Swagger UI:** `http://127.0.0.1:8000/docs`
**ReDoc:** `http://127.0.0.1:8000/redoc`


---


## 🎥 Demo Video

👉 [Watch Demo](https://drive.google.com/file/d/1TXH3j-ELbdrK4oTvKIDtlYdssq1c-Hsd/view?usp=sharing)


---

## 📄 License

This project is open source and available under the [MIT License](LICENSE).

---
