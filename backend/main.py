from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from routers import auth, customers, items, vendors, bills, invoices, inventory, company

app = FastAPI(title="CRM API")

origins = [
    "http://localhost:5173",
    "http://127.0.0.1:5173",
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth.router)
app.include_router(company.router)
app.include_router(customers.router)
app.include_router(items.router)
app.include_router(vendors.router)
app.include_router(bills.router)
app.include_router(invoices.router)
app.include_router(inventory.router)


@app.get("/")
def root():
    return {"message": "Welcome to the CRM API"}
