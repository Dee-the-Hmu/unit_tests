from reports import get_report

def test_get_report(mocker): 
    mock_report_service = mocker.patch("reports.ReportService")

    mock_report_service.return_value.fetch.return_value = {"status": "complete"}

    result = get_report() 

    assert result == {"status": "complete"}

    mock_report_service.assert_called_once_with()
    mock_report_service.return_value.fetch.assert_called_once_with()


    