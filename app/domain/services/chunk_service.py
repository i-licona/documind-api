import os
import uuid
import shutil
from app.shared.exeptions.app_exception import AppException
from app.infrastructure.store.kafka_producer import KafkaProducer
from app.infrastructure.storage.minio_storage import MinioStorage
from app.infrastructure.database.repositories.document_repository import DocumentRepository
from app.infrastructure.database.repositories.document_type_repository import DocumentTypeRepository

BASE_UPLOAD_PATH = "tmp/uploads"


class ChunkService:

    @staticmethod
    async def init_upload():

        upload_id = str(uuid.uuid4())

        upload_path = f"{BASE_UPLOAD_PATH}/{upload_id}"

        os.makedirs(upload_path, exist_ok=True)

        return upload_id
    
    @staticmethod
    async def save_chunk(upload_id: str, chunk_number: int, chunk):

        upload_path = f"{BASE_UPLOAD_PATH}/{upload_id}"

        if not os.path.exists(upload_path):
            raise AppException(
                type="https://tools.ietf.org/html/rfc7231#section-6.5.4",
                title="Not Found",
                status=404,
                detail="Upload ID not found"
            )

        chunk_filename = f"{upload_path}/chunk_{chunk_number}"
        with open(chunk_filename, "wb") as f:
            content = await chunk.read()
            f.write(content)

    @staticmethod
    async def complete_upload(
        upload_id: str,
        filename: str,
        document_code: str,
        user_id: str,
        customer_id: str
    ):

        upload_path = f"{BASE_UPLOAD_PATH}/{upload_id}"

        if not os.path.exists(upload_path):

            raise AppException(
                type="invalid-upload",
                title="Invalid upload",
                status=404,
                detail="Upload ID does not exist"
            )

        os.makedirs("storage", exist_ok=True)

        final_path = f"storage/{filename}"

        chunks = sorted(
            os.listdir(upload_path),
            key=lambda x: int(x.split("_")[1])
        )

        with open(final_path, "wb") as final_file:

            for chunk_name in chunks:

                chunk_path = f"{upload_path}/{chunk_name}"

                with open(chunk_path, "rb") as chunk_file:

                    shutil.copyfileobj(
                        chunk_file,
                        final_file
                    )
        storage_result = MinioStorage.upload_file(final_path, filename)

        document_type = await DocumentTypeRepository.get_by_code(document_code)

        document = await DocumentRepository.create_document(
            user_id=user_id,
            customer_id=customer_id,
            document_type_id=document_type.id,
            filename=filename,
            bucket=storage_result["bucket"],
            object_key=storage_result["object_name"]
        )
        os.remove(final_path)
        shutil.rmtree(upload_path)

        await KafkaProducer.publish(
            topic="document-uploaded",
            event={
                "document_id": str(document.id),
                "user_id": str(document.user_id),
                "document_type": document_type.code,
                "bucket": document.bucket,
                "object_key": document.object_key
            }
        )

        return document