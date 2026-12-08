def application(environ, start_response):
    status = '200 OK'
    response_headers = [('Content-type', 'text/plain; charset=utf-8')]
    start_response(status, response_headers)
    query_string = environ.get('QUERY_STRING', '')
    method = environ.get('REQUEST_METHOD', '')
    return [f"Method: {method}\nGET: {query_string}".encode('utf-8')]
