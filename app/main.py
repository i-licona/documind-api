from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from fastapi.middleware.cors import CORSMiddleware
from app.application.routes.docs_router import router as docs_router
from app.application.routes.users_router import router as users_router
from app.application.routes.auth_router import router as auth_router
from app.application.routes.document_type_router import router as document_type_router
from app.application.routes.customer_router import router as customer_router
from app.application.routes.ine_data_router import router as ine_data_router
from app.application.routes.curp_data_router import router as curp_data_router
from app.application.routes.acta_nacimiento_data_router import router as acta_nacimiento_data_router
from app.application.routes.csf_data_router import router as csf_data_router
from app.shared.exeptions.app_exception import AppException


app = FastAPI(
    title="DocuMind API",
    version="1.0.0"
)


# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:3000"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.exception_handler(AppException)
async def app_exception_handler(
    request: Request,
    exc: AppException
):

    return JSONResponse(
        status_code=exc.status,
        content={
            "type": exc.type,
            "title": exc.title,
            "status": exc.status,
            "detail": exc.detail
        }
    )

app.include_router(auth_router)
app.include_router(docs_router)
app.include_router(users_router)
app.include_router(document_type_router)
app.include_router(customer_router)
app.include_router(ine_data_router)
app.include_router(curp_data_router)
app.include_router(acta_nacimiento_data_router)
app.include_router(csf_data_router)