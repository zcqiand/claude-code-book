from fastapi import FastAPI, Request, Depends
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates

app = FastAPI()
templates = Jinja2Templates(directory="app/templates")

@app.get("/api/v1/dashboard", response_class=HTMLResponse)
async def dashboard(request: Request, user_id: int = 1):
    from app.models import User, ExpenseReport
    from sqlalchemy.orm import Session
    from app.database import get_session

    session = next(get_session())
    user = session.query(User).get(user_id)

    if user.role == "employee":
        reports = session.query(ExpenseReport).filter_by(
            submitter_id=user_id).all()
        return templates.TemplateResponse("employee.html", {
            "request": request, "user": user, "reports": reports
        })
    elif user.role == "manager":
        # 查询下属的待审批单子
        subordinates = session.query(User).filter_by(
            manager_id=user_id).all()
        sub_ids = [u.id for u in subordinates]
        pending = session.query(ExpenseReport).filter(
            ExpenseReport.submitter_id.in_(sub_ids),
            ExpenseReport.status == "pending_manager"
        ).all()
        return templates.TemplateResponse("manager.html", {
            "request": request, "user": user, "pending": pending
        })
    elif user.role == "finance":
        pending = session.query(ExpenseReport).filter_by(
            status="pending_finance").all()
        return templates.TemplateResponse("finance.html", {
            "request": request, "user": user, "pending": pending
        })