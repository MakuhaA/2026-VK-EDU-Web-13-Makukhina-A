def application(environ, start_response):
    status = '200 OK'
    response_headers = [('Content-type', 'text/plain; charset=utf-8')]
    start_response(status, response_headers)

    method = environ.get('REQUEST_METHOD', '')
    query_string = environ.get('QUERY_STRING', '')

    try:
        request_body_size = int(environ.get('CONTENT_LENGTH', 0))
    except (ValueError):
        request_body_size = 0
    request_body = environ['wsgi.input'].read(request_body_size).decode('utf-8')

    response = f"Method: {method}\nGET params: {query_string}\nPOST params: {request_body}"
    return [response.encode('utf-8')]