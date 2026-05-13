from sqlalchemy import (
    String,
    Boolean,
    Integer,
    Date,
    DateTime,
    Enum as SAEnum,
    JSON,
    ForeignKey,
)
from sqlalchemy.orm import Mapped, mapped_column, relationship
from datetime import datetime
import enum
from app.db.base import Base


class RoleClassification(str, enum.Enum):
    FOREMAN = "FOREMAN"
    PA_PANEL = "PA_PANEL"
    PA_OUTSIDE = "PA_OUTSIDE"
    PC = "PC"
    LEARNER = "LEARNER"
    RELIEF_OPERATOR = "RELIEF_OPERATOR"


class CrewAssignment(str, enum.Enum):
    SHIFT_1 = "SHIFT_1"
    SHIFT_2 = "SHIFT_2"
    SHIFT_3 = "SHIFT_3"
    SHIFT_4 = "SHIFT_4"


class Personnel(Base):
    __tablename__ = "personnel"

    employee_id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    employee_number: Mapped[str] = mapped_column(String(50), unique=True, index=True, nullable=False)
    full_name: Mapped[str] = mapped_column(String(255), nullable=False)
    email: Mapped[str | None] = mapped_column(String(255), unique=True)
    phone_number: Mapped[str | None] = mapped_column(String(50))

    role_classification: Mapped[RoleClassification] = mapped_column(SAEnum(RoleClassification), nullable=False)
    crew_assignment: Mapped[CrewAssignment | None] = mapped_column(SAEnum(CrewAssignment))

    qualification_matrix: Mapped[dict] = mapped_column(JSON, default={})

    shutdown_certified: Mapped[bool] = mapped_column(Boolean, default=False)

    medical_expiry: Mapped[Date | None] = mapped_column(Date)

    overtime_hours_30d: Mapped[int] = mapped_column(Integer, default=0)

    active_status: Mapped[bool] = mapped_column(Boolean, default=True)

    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)
    updated_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)


class ShiftCode(Base):
    __tablename__ = "shift_code"

    code: Mapped[str] = mapped_column(String(10), primary_key=True)
    description: Mapped[str | None] = mapped_column(String(255))
    operational_state: Mapped[str | None] = mapped_column(String(100))
    payable: Mapped[bool] = mapped_column(Boolean, default=False)
    payable_hours: Mapped[int] = mapped_column(Integer, default=0)
    overtime_eligible: Mapped[bool] = mapped_column(Boolean, default=False)
    counts_as_rest: Mapped[bool] = mapped_column(Boolean, default=False)
    activation_possible: Mapped[bool] = mapped_column(Boolean, default=False)
    fatigue_category: Mapped[str | None] = mapped_column(String(50))


class ShiftSourceType(str, enum.Enum):
    BASELINE = "BASELINE"
    OVERRIDE = "OVERRIDE"
    AUTO_RESOLUTION = "AUTO_RESOLUTION"


class ShiftInstance(Base):
    __tablename__ = "shift_instances"

    shift_instance_id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    employee_id: Mapped[int | None] = mapped_column(ForeignKey("personnel.employee_id"), index=True)
    roster_date: Mapped[Date] = mapped_column(Date, index=True, nullable=False)
    shift_code: Mapped[str] = mapped_column(ForeignKey("shift_code.code"), nullable=False)

    start_datetime_utc: Mapped[datetime] = mapped_column(DateTime, nullable=False)
    end_datetime_utc: Mapped[datetime] = mapped_column(DateTime, nullable=False)

    timezone: Mapped[str] = mapped_column(String(50), default="UTC")
    revision_number: Mapped[int] = mapped_column(Integer, default=0)
    source_type: Mapped[ShiftSourceType] = mapped_column(SAEnum(ShiftSourceType))
    activated_from_sc: Mapped[bool] = mapped_column(Boolean, default=False)

    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)


class RevisionEvent(Base):
    __tablename__ = "revision_event"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    entity_type: Mapped[str] = mapped_column(String(100), nullable=False)
    entity_id: Mapped[str | None] = mapped_column(String(100))
    payload: Mapped[dict] = mapped_column(JSON, nullable=False)
    created_by: Mapped[str] = mapped_column(String(100), nullable=False)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)
    revision_number: Mapped[int] = mapped_column(Integer, nullable=False)


class ShiftException(Base):
    __tablename__ = "shift_exceptions"

    class ExceptionCode(str, enum.Enum):
        L = "L"
        S = "S"
        C = "C"
        MED = "MED"
        SD = "SD"
        UL = "UL"

    exception_id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    employee_id: Mapped[int] = mapped_column(ForeignKey("personnel.employee_id"), index=True)
    roster_date: Mapped[Date] = mapped_column(Date, nullable=False)
    original_shift_code: Mapped[str | None] = mapped_column(String(10))
    override_shift_code: Mapped[str | None] = mapped_column(String(10))
    reason_code: Mapped[ExceptionCode] = mapped_column(SAEnum(ExceptionCode))
    comments: Mapped[str | None] = mapped_column(String(500))
    created_by: Mapped[str] = mapped_column(String(100))
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)
    updated_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)


class AuditLog(Base):
    __tablename__ = "audit_log"

    audit_id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    user_id: Mapped[str] = mapped_column(String(100))
    action_type: Mapped[str] = mapped_column(String(100))
    entity_type: Mapped[str] = mapped_column(String(100))
    entity_id: Mapped[str | None] = mapped_column(String(100))
    previous_value: Mapped[dict | None] = mapped_column(JSON)
    new_value: Mapped[dict | None] = mapped_column(JSON)
    ip_address: Mapped[str | None] = mapped_column(String(100))
    timestamp: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)


class SimulationRun(Base):
    __tablename__ = "simulation_runs"

    simulation_id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    name: Mapped[str | None] = mapped_column(String(255))
    created_by: Mapped[str | None] = mapped_column(String(100))
    start_date: Mapped[Date | None] = mapped_column(Date)
    end_date: Mapped[Date | None] = mapped_column(Date)
    scenario_payload: Mapped[dict | None] = mapped_column(JSON)
    solver_result: Mapped[dict | None] = mapped_column(JSON)
    risk_score: Mapped[float | None] = mapped_column(Integer)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)

