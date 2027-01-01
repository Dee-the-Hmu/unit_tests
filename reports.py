from services import ReportService

def get_report():
    service = ReportService() # an instance
    return service.fetch()

