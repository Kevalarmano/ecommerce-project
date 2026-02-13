## Python requests module
The `requests` module is a Python library used to send HTTP requests in a simple way. It lets a program act like a client (like a browser) and communicate with web servers. With it, you can send GET requests to fetch data, POST requests to submit data, and other HTTP methods like PUT, PATCH, and DELETE.

Typical usage:
- You provide a URL.
- Optionally include headers, query parameters, JSON data, form data, authentication, and timeouts.
- The server returns a response containing a status code (e.g., 200 or 404), headers, and a body (text/JSON/binary).
- You handle the result in Python.

Common patterns:
- GET data from an API and parse JSON from the response.
- POST form data or JSON to create resources.
- Add a timeout so your program doesn’t hang forever.
- Check status codes and handle failures safely.
## JSON
JSON (JavaScript Object Notation) is a lightweight text format for representing structured data using objects (key/value) and arrays. It is widely used for APIs because it is easy to read and easy for programs to parse.

Advantages (at least 4):
1. Compact and usually smaller than XML, so it’s efficient for networks.
2. Maps naturally to objects/dictionaries and lists in many languages.
3. Easy for humans to read and write.
4. Very common for REST APIs and has strong tooling support.

Disadvantages (at least 4):
1. No built-in support for comments (some tools allow extensions, but not standard).
2. Strict formatting rules; small syntax errors break parsing easily.
3. Does not formally support schemas in the same built-in way XML does (you can use JSON Schema, but it’s separate).
4. Less suitable for document-style data that needs mixed content and markup.

## XML
XML (eXtensible Markup Language) is a text format that uses tags to represent data. It is often used for document-like structures and systems that need strict structure definitions.

Advantages (at least 4):
1. Supports complex document structures and mixed content (text + tags).
2. Strong support for validation via DTD/XSD schemas.
3. Namespaces help avoid naming conflicts in large systems.
4. Mature standards and widely used in enterprise and legacy systems.

Disadvantages (at least 4):
1. Verbose; files are often larger than JSON.
2. More complex to parse and produce.
3. Harder for humans to read quickly compared to JSON.
4. Can be overkill for simple API data and increases bandwidth usage.
## RESTful API
A RESTful API is a way for clients and servers to communicate over HTTP using standard methods. The key idea is that the server exposes resources (like products, orders, users) at URLs, and clients use HTTP verbs to interact with them:
- GET to read data
- POST to create
- PUT/PATCH to update
- DELETE to remove

How it works:
- The client sends an HTTP request to a resource endpoint (e.g., /api/products/5).
- The server processes the request, applies rules/security, and returns an HTTP response with a status code and data (often JSON).
- REST typically aims to be stateless: each request contains what’s needed to process it, rather than relying on server-side session state.

Advantages (at least 4):
1. Uses HTTP standards, so it works well with browsers, proxies, caches, and existing tools.
2. Scales well because stateless requests reduce server complexity.
3. Clear separation between client and server, allowing independent development.
4. Widely supported; easy to integrate with many languages and platforms.

Disadvantages (at least 4):
1. Statelessness can require extra data in each request (e.g., tokens), increasing complexity.
2. Over/under-fetching can happen if endpoints are not designed carefully.
3. No single strict rulebook for “REST”; teams may implement inconsistently.
4. Versioning and backward compatibility can be difficult as APIs evolve.
