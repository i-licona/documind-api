from app.infrastructure.database.database import engine
from app.infrastructure.database.database import Base

from app.domain.models.database.user import User
from app.domain.models.database.document import Document
from app.domain.models.database.document_type import DocumentType
from app.domain.models.database.curp_data import CurpData
from app.domain.models.database.ine_data import IneData
from app.domain.models.database.acta_nacimiento_data import ActaNacimientoData
from app.domain.models.database.comprobante_domicilio_data import ComprobanteDomicilioData
from app.domain.models.database.csf_data import CsfData
from app.domain.models.database.customer import Customer



Base.metadata.create_all(bind=engine)

print("Tables created")