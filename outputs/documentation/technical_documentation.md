# Online Bookstore - Complete Technical Documentation Suite

## 1. Project README with Quick Start Guide

```markdown
# Online Bookstore

A comprehensive e-commerce platform for book sales with user management, inventory tracking, and order processing capabilities.

## Features

- **User Management**: Registration, authentication, and profile management
- **Book Catalog**: Advanced search by title, author, ISBN, and publisher
- **Shopping Cart**: Quantity management and persistent cart storage
- **Order Processing**: Secure checkout with mock payment processing
- **Inventory Management**: Real-time stock tracking and management
- **Admin Panel**: Book and inventory management interface
- **Email Notifications**: Order confirmations and shipping updates
- **Return Management**: Return and refund request processing

## Technology Stack

- **Frontend**: React 18+ with TypeScript
- **Backend**: .NET 8 Web API
- **Database**: SQL Server 2022
- **Authentication**: JWT tokens
- **Email**: SMTP integration
- **Payment**: Mock payment processor

## Quick Start

### Prerequisites

- Node.js 18+
- .NET 8 SDK
- SQL Server 2022 (or SQL Server Express)
- Git

### Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/your-org/online-bookstore.git
   cd online-bookstore
   ```

2. **Setup Backend**
   ```bash
   cd backend
   dotnet restore
   dotnet ef database update
   dotnet run
   ```

3. **Setup Frontend**
   ```bash
   cd frontend
   npm install
   npm start
   ```

4. **Access the application**
   - Frontend: http://localhost:3000
   - Backend API: http://localhost:5000
   - Swagger UI: http://localhost:5000/swagger

### Default Admin Account

- Email: admin@bookstore.com
- Password: Admin123!

## Project Structure

```
online-bookstore/
├── backend/                 # .NET Web API
│   ├── src/
│   │   ├── Controllers/     # API controllers
│   │   ├── Models/         # Data models
│   │   ├── Services/       # Business logic
│   │   ├── Data/           # Entity Framework context
│   │   └── Middleware/     # Custom middleware
│   ├── tests/              # Unit and integration tests
│   └── docs/               # API documentation
├── frontend/               # React application
│   ├── src/
│   │   ├── components/     # React components
│   │   ├── pages/          # Page components
│   │   ├── services/       # API services
│   │   ├── hooks/          # Custom hooks
│   │   └── utils/          # Utility functions
│   └── public/             # Static assets
├── database/               # Database scripts
├── docs/                   # Documentation
└── deployment/             # Deployment configurations
```

## Documentation

- [Developer Setup Guide](docs/developer-setup.md)
- [API Documentation](docs/api-documentation.md)
- [Architecture Decision Records](docs/adrs/)
- [Database Schema](docs/database-schema.md)
- [Deployment Guide](docs/deployment.md)
- [Operations Runbook](docs/operations-runbook.md)
- [Troubleshooting Guide](docs/troubleshooting.md)

## Contributing

Please read [CONTRIBUTING.md](CONTRIBUTING.md) for details on our code of conduct and the process for submitting pull requests.

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.
```

## 2. Architecture Decision Records (ADRs)

### ADR-001: Technology Stack Selection

```markdown
# ADR-001: Technology Stack Selection

## Status
Accepted

## Context
We need to select appropriate technologies for building a scalable online bookstore platform that supports user management, inventory tracking, and order processing.

## Decision
- **Frontend**: React with TypeScript
- **Backend**: .NET 8 Web API
- **Database**: SQL Server 2022
- **Authentication**: JWT tokens
- **ORM**: Entity Framework Core

## Rationale
- React provides excellent user experience with component reusability
- .NET 8 offers robust performance and enterprise-grade features
- SQL Server provides ACID compliance for financial transactions
- JWT tokens enable stateless authentication
- Entity Framework Core simplifies database operations

## Consequences
- Positive: Strong type safety, excellent tooling, scalable architecture
- Negative: Microsoft-centric stack may limit deployment options
```

### ADR-002: Authentication Strategy

```markdown
# ADR-002: Authentication Strategy

## Status
Accepted

## Context
The system requires secure user authentication with support for both customers and administrators.

## Decision
Implement JWT-based authentication with role-based authorization.

## Rationale
- Stateless authentication scales better
- JWT tokens can carry user claims
- Industry standard approach
- Supports both web and mobile clients

## Implementation
- Access tokens: 15-minute expiry
- Refresh tokens: 7-day expiry
- Role-based claims: Customer, Admin
- Secure HTTP-only cookies for refresh tokens

## Consequences
- Positive: Scalable, secure, standard approach
- Negative: Token management complexity, logout challenges
```

### ADR-003: Payment Processing Architecture

```markdown
# ADR-003: Payment Processing Architecture

## Status
Accepted

## Context
The system requires secure payment processing while using mock payments for development and testing.

## Decision
Implement a payment abstraction layer with mock payment processor.

## Architecture
```
PaymentController -> IPaymentService -> MockPaymentProcessor
```

## Implementation
- Payment interface for future real processor integration
- Mock processor returns success/failure based on card number patterns
- Secure storage of payment attempts (no real card data)
- Audit trail for all payment operations

## Consequences
- Positive: Easy testing, future extensibility, secure design
- Negative: Additional abstraction layer complexity
```

### ADR-004: Database Design Strategy

```markdown
# ADR-004: Database Design Strategy

## Status
Accepted

## Context
Need to design a database schema that supports e-commerce operations with proper normalization and performance.

## Decision
Use normalized relational database design with Entity Framework Code-First approach.

## Key Design Decisions
- Separate tables for Users, Books, Orders, OrderItems
- Soft deletes for audit trail
- Optimistic concurrency for inventory management
- Indexed columns for search performance

## Schema Highlights
- Users table with role-based access
- Books table with full-text search capabilities
- Orders with status tracking
- Inventory with stock level management

## Consequences
- Positive: Data integrity, query performance, maintainability
- Negative: Complex joins for some queries, migration management
```

### ADR-005: Frontend State Management

```markdown
# ADR-005: Frontend State Management

## Status
Accepted

## Context
React application needs efficient state management for user sessions, shopping cart, and application data.

## Decision
Use React Context API with custom hooks for state management.

## Implementation
- AuthContext for user authentication state
- CartContext for shopping cart management
- Custom hooks for API data fetching
- Local storage for cart persistence

## Rationale
- Simpler than Redux for this application size
- Built-in React solution
- Good performance with proper optimization
- Easy to test and maintain

## Consequences
- Positive: Simpler codebase, fewer dependencies
- Negative: May need refactoring if application grows significantly
```

## 3. API Documentation (OpenAPI Format)

```yaml
openapi: 3.0.3
info:
  title: Online Bookstore API
  description: Comprehensive API for online bookstore operations
  version: 1.0.0
  contact:
    name: Development Team
    email: dev@bookstore.com
servers:
  - url: http://localhost:5000/api
    description: Development server
  - url: https://api.bookstore.com
    description: Production server

paths:
  /auth/register:
    post:
      tags:
        - Authentication
      summary: Register new user
      requestBody:
        required: true
        content:
          application/json:
            schema:
              $ref: '#/components/schemas/RegisterRequest'
      responses:
        '201':
          description: User registered successfully
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/AuthResponse'
        '400':
          description: Invalid request data
        '409':
          description: User already exists

  /auth/login:
    post:
      tags:
        - Authentication
      summary: User login
      requestBody:
        required: true
        content:
          application/json:
            schema:
              $ref: '#/components/schemas/LoginRequest'
      responses:
        '200':
          description: Login successful
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/AuthResponse'
        '401':
          description: Invalid credentials

  /auth/refresh:
    post:
      tags:
        - Authentication
      summary: Refresh access token
      security:
        - bearerAuth: []
      responses:
        '200':
          description: Token refreshed
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/TokenResponse'
        '401':
          description: Invalid refresh token

  /books:
    get:
      tags:
        - Books
      summary: Search books
      parameters:
        - name: query
          in: query
          schema:
            type: string
          description: Search query
        - name: author
          in: query
          schema:
            type: string
          description: Filter by author
        - name: publisher
          in: query
          schema:
            type: string
          description: Filter by publisher
        - name: isbn
          in: query
          schema:
            type: string
          description: Filter by ISBN
        - name: page
          in: query
          schema:
            type: integer
            default: 1
          description: Page number
        - name: pageSize
          in: query
          schema:
            type: integer
            default: 20
          description: Items per page
      responses:
        '200':
          description: Books retrieved successfully
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/BookSearchResponse'

    post:
      tags:
        - Books
      summary: Add new book (Admin only)
      security:
        - bearerAuth: []
      requestBody:
        required: true
        content:
          application/json:
            schema:
              $ref: '#/components/schemas/CreateBookRequest'
      responses:
        '201':
          description: Book created successfully
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/Book'
        '401':
          description: Unauthorized
        '403':
          description: Forbidden - Admin access required

  /books/{id}:
    get:
      tags:
        - Books
      summary: Get book by ID
      parameters:
        - name: id
          in: path
          required: true
          schema:
            type: integer
      responses:
        '200':
          description: Book retrieved successfully
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/Book'
        '404':
          description: Book not found

    put:
      tags:
        - Books
      summary: Update book (Admin only)
      security:
        - bearerAuth: []
      parameters:
        - name: id
          in: path
          required: true
          schema:
            type: integer
      requestBody:
        required: true
        content:
          application/json:
            schema:
              $ref: '#/components/schemas/UpdateBookRequest'
      responses:
        '200':
          description: Book updated successfully
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/Book'
        '401':
          description: Unauthorized
        '403':
          description: Forbidden
        '404':
          description: Book not found

    delete:
      tags:
        - Books
      summary: Delete book (Admin only)
      security:
        - bearerAuth: []
      parameters:
        - name: id
          in: path
          required: true
          schema:
            type: integer
      responses:
        '204':
          description: Book deleted successfully
        '401':
          description: Unauthorized
        '403':
          description: Forbidden
        '404':
          description: Book not found

  /cart:
    get:
      tags:
        - Shopping Cart
      summary: Get user's cart
      security:
        - bearerAuth: []
      responses:
        '200':
          description: Cart retrieved successfully
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/Cart'
        '401':
          description: Unauthorized

    post:
      tags:
        - Shopping Cart
      summary: Add item to cart
      security:
        - bearerAuth: []
      requestBody:
        required: true
        content:
          application/json:
            schema:
              $ref: '#/components/schemas/AddToCartRequest'
      responses:
        '200':
          description: Item added to cart
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/Cart'
        '400':
          description: Invalid request
        '401':
          description: Unauthorized

  /cart/items/{itemId}:
    put:
      tags:
        - Shopping Cart
      summary: Update cart item quantity
      security:
        - bearerAuth: []
      parameters:
        - name: itemId
          in: path
          required: true
          schema:
            type: integer
      requestBody:
        required: true
        content:
          application/json:
            schema:
              $ref: '#/components/schemas/UpdateCartItemRequest'
      responses:
        '200':
          description: Cart item updated
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/Cart'
        '401':
          description: Unauthorized
        '404':
          description: Cart item not found

    delete:
      tags:
        - Shopping Cart
      summary: Remove item from cart
      security:
        - bearerAuth: []
      parameters:
        - name: itemId
          in: path
          required: true
          schema:
            type: integer
      responses:
        '200':
          description: Item removed from cart
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/Cart'
        '401':
          description: Unauthorized
        '404':
          description: Cart item not found

  /orders:
    get:
      tags:
        - Orders
      summary: Get user's order history
      security:
        - bearerAuth: []
      parameters:
        - name: page
          in: query
          schema:
            type: integer
            default: 1
        - name: pageSize
          in: query
          schema:
            type: integer
            default: 10
      responses:
        '200':
          description: Orders retrieved successfully
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/OrderHistoryResponse'
        '401':
          description: Unauthorized

    post:
      tags:
        - Orders
      summary: Create new order
      security:
        - bearerAuth: []
      requestBody:
        required: true
        content:
          application/json:
            schema:
              $ref: '#/components/schemas/CreateOrderRequest'
      responses:
        '201':
          description: Order created successfully
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/Order'
        '400':
          description: Invalid request
        '401':
          description: Unauthorized

  /orders/{id}:
    get:
      tags:
        - Orders
      summary: Get order details
      security:
        - bearerAuth: []
      parameters:
        - name: id
          in: path
          required: true
          schema:
            type: integer
      responses:
        '200':
          description: Order retrieved successfully
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/Order'
        '401':
          description: Unauthorized
        '404':
          description: Order not found

  /orders/{id}/return:
    post:
      tags:
        - Orders
      summary: Request order return
      security:
        - bearerAuth: []
      parameters:
        - name: id
          in: path
          required: true
          schema:
            type: integer
      requestBody:
        required: true
        content:
          application/json:
            schema:
              $ref: '#/components/schemas/ReturnRequest'
      responses:
        '201':
          description: Return request created
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/ReturnRequestResponse'
        '400':
          description: Invalid request
        '401':
          description: Unauthorized
        '404':
          description: Order not found

  /users/profile:
    get:
      tags:
        - Users
      summary: Get user profile
      security:
        - bearerAuth: []
      responses:
        '200':
          description: Profile retrieved successfully
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/UserProfile'
        '401':
          description: Unauthorized

    put:
      tags:
        - Users
      summary: Update user profile
      security:
        - bearerAuth: []
      requestBody:
        required: true
        content:
          application/json:
            schema:
              $ref: '#/components/schemas/UpdateProfileRequest'
      responses:
        '200':
          description: Profile updated successfully
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/UserProfile'
        '400':
          description: Invalid request
        '401':
          description: Unauthorized

  /users/addresses:
    get:
      tags:
        - Users
      summary: Get user addresses
      security:
        - bearerAuth: []
      responses:
        '200':
          description: Addresses retrieved successfully
          content:
            application/json:
              schema:
                type: array
                items:
                  $ref: '#/components/schemas/Address'
        '401':
          description: Unauthorized

    post:
      tags:
        - Users
      summary: Add new address
      security:
        - bearerAuth: []
      requestBody:
        required: true
        content:
          application/json:
            schema:
              $ref: '#/components/schemas/CreateAddressRequest'
      responses:
        '201':
          description: Address created successfully
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/Address'
        '400':
          description: Invalid request
        '401':
          description: Unauthorized

components:
  securitySchemes:
    bearerAuth:
      type: http
      scheme: bearer
      bearerFormat: JWT

  schemas:
    RegisterRequest:
      type: object
      required:
        - email
        - password
        - firstName
        - lastName
      properties:
        email:
          type: string
          format: email
        password:
          type: string
          minLength: 8
        firstName:
          type: string
        lastName:
          type: string
        phoneNumber:
          type: string

    LoginRequest:
      type: object
      required:
        - email
        - password
      properties:
        email:
          type: string
          format: email
        password:
          type: string

    AuthResponse:
      type: object
      properties:
        accessToken:
          type: string
        refreshToken:
          type: string
        user:
          $ref: '#/components/schemas/User'

    TokenResponse:
      type: object
      properties:
        accessToken:
          type: string
        refreshToken:
          type: string

    User:
      type: object
      properties:
        id:
          type: integer
        email:
          type: string
        firstName:
          type: string
        lastName:
          type: string
        role:
          type: string
          enum: [Customer, Admin]
        createdAt:
          type: string
          format: date-time

    Book:
      type: object
      properties:
        id:
          type: integer
        title:
          type: string
        author:
          type: string
        isbn:
          type: string
        publisher:
          type: string
        publishedDate:
          type: string
          format: date
        price:
          type: number
          format: decimal
        description:
          type: string
        imageUrl:
          type: string
        stockQuantity:
          type: integer
        category:
          type: string

    BookSearchResponse:
      type: object
      properties:
        books:
          type: array
          items:
            $ref: '#/components/schemas/Book'
        totalCount:
          type: integer
        page:
          type: integer
        pageSize:
          type: integer
        totalPages:
          type: integer

    CreateBookRequest:
      type: object
      required:
        - title
        - author
        - isbn
        - price
      properties:
        title:
          type: string
        author:
          type: string
        isbn:
          type: string
        publisher:
          type: string
        publishedDate:
          type: string
          format: date
        price:
          type: number
          format: decimal
        description:
          type: string
        imageUrl:
          type: string
        stockQuantity:
          type: integer
        category:
          type: string

    UpdateBookRequest:
      type: object
      properties:
        title:
          type: string
        author:
          type: string
        publisher:
          type: string
        publishedDate:
          type: string
          format: date
        price:
          type: number
          format: decimal
        description:
          type: string
        imageUrl:
          type: string
        stockQuantity:
          type: integer
        category:
          type: string

    Cart:
      type: object
      properties:
        id:
          type: integer
        userId:
          type: integer
        items:
          type: array
          items:
            $ref: '#/components/schemas/CartItem'
        totalAmount:
          type: number
          format: decimal
        updatedAt:
          type: string
          format: date-time

    CartItem:
      type: object
      properties:
        id:
          type: integer
        bookId:
          type: integer
        book:
          $ref: '#/components/schemas/Book'
        quantity:
          type: integer
        unitPrice:
          type: number
          format: decimal
        totalPrice:
          type: number
          format: decimal

    AddToCartRequest:
      type: object
      required:
        - bookId
        - quantity
      properties:
        bookId:
          type: integer
        quantity:
          type: integer
          minimum: 1

    UpdateCartItemRequest:
      type: object
      required:
        - quantity
      properties:
        quantity:
          type: integer
          minimum: 1

    Order:
      type: object
      properties:
        id:
          type: integer
        userId:
          type: integer
        orderNumber:
          type: string
        status:
          type: string
          enum: [Pending, Processing, Shipped, Delivered, Cancelled]
        items:
          type: array
          items:
            $ref: '#/components/schemas/OrderItem'
        shippingAddress:
          $ref: '#/components/schemas/Address'
        billingAddress:
          $ref: '#/components/schemas/Address'
        subtotal:
          type: number
          format: decimal
        tax:
          type: number
          format: decimal
        shipping:
          type: number
          format: decimal
        total:
          type: number
          format: decimal
        paymentStatus:
          type: string
          enum: [Pending, Completed, Failed, Refunded]
        createdAt:
          type: string
          format: date-time
        updatedAt:
          type: string
          format: date-time

    OrderItem:
      type: object
      properties:
        id:
          type: integer
        bookId:
          type: integer
        book:
          $ref: '#/components/schemas/Book'
        quantity:
          type: integer
        unitPrice:
          type: number
          format: decimal
        totalPrice:
          type: number
          format: decimal

    CreateOrderRequest:
      type: object
      required:
        - shippingAddressId
        - billingAddressId
        - paymentMethod
      properties:
        shippingAddressId:
          type: integer
        billingAddressId:
          type: integer
        paymentMethod:
          $ref: '#/components/schemas/PaymentMethod'

    PaymentMethod:
      type: object
      required:
        - cardNumber
        - expiryMonth
        - expiryYear
        - cvv
        - cardHolderName
      properties:
        cardNumber:
          type: string
        expiryMonth:
          type: integer
          minimum: 1
          maximum: 12
        expiryYear:
          type: integer
        cvv:
          type: string
        cardHolderName:
          type: string

    OrderHistoryResponse:
      type: object
      properties:
        orders:
          type: array
          items:
            $ref: '#/components/schemas/Order'
        totalCount:
          type: integer
        page:
          type: integer
        pageSize:
          type: integer
        totalPages:
          type: integer

    ReturnRequest:
      type: object
      required:
        - reason
        - items
      properties:
        reason:
          type: string
        description:
          type: string
        items:
          type: array
          items:
            $ref: '#/components/schemas/ReturnItem'

    ReturnItem:
      type: object
      required:
        - orderItemId
        - quantity
      properties:
        orderItemId:
          type: integer
        quantity:
          type: integer
        reason:
          type: string

    ReturnRequestResponse:
      type: object
      properties:
        id:
          type: integer
        orderId:
          type: integer
        status:
          type: string
          enum: [Pending, Approved, Rejected, Completed]
        reason:
          type: string
        description:
          type: string
        items:
          type: array
          items:
            $ref: '#/components/schemas/ReturnItem'
        createdAt:
          type: string
          format: date-time

    UserProfile:
      type: object
      properties:
        id:
          type: integer
        email:
          type: string
        firstName:
          type: string
        lastName:
          type: string
        phoneNumber:
          type: string
        dateOfBirth:
          type: string
          format: date
        createdAt:
          type: string
          format: date-time

    UpdateProfileRequest:
      type: object
      properties:
        firstName:
          type: string
        lastName:
          type: string
        phoneNumber:
          type: string
        dateOfBirth:
          type: string
          format: date

    Address:
      type: object
      properties:
        id:
          type: integer
        userId:
          type: integer
        type:
          type: string
          enum: [Shipping, Billing, Both]
        firstName:
          type: string
        lastName:
          type: string
        company:
          type: string
        addressLine1:
          type: string
        addressLine2:
          type: string
        city:
          type: string
        state:
          type: string
        postalCode:
          type: string
        country:
          type: string
        phoneNumber:
          type: string
        isDefault:
          type: boolean

    CreateAddressRequest:
      type: object
      required:
        - type
        - firstName
        - lastName
        - addressLine1
        - city
        - state
        - postalCode
        - country
      properties:
        type:
          type: string
          enum: [Shipping, Billing, Both]
        firstName:
          type: string
        lastName:
          type: string
        company:
          type: string
        addressLine1:
          type: string
        addressLine2:
          type: string
        city:
          type: string
        state:
          type: string
        postalCode:
          type: string
        country:
          type: string
        phoneNumber:
          type: string
        isDefault:
          type: boolean

    Error:
      type: object
      properties:
        message:
          type: string
        details:
          type: string
        timestamp:
          type: string
          format: date-time
```

## 4. Developer Setup Guide

```markdown
# Developer Setup Guide

This guide will help you set up the Online Bookstore development environment on your local machine.

## Prerequisites

### Required Software

1. **Node.js 18+**
   - Download from [nodejs.org](https://nodejs.org/)
   - Verify installation: `node --version`

2. **.NET 8 SDK**
   - Download from [dotnet.microsoft.com](https://dotnet.microsoft.com/download)
   - Verify installation: `dotnet --version`

3. **SQL Server 2022 or SQL Server Express**
   - Download SQL Server Express from [Microsoft](https://www.microsoft.com/en-us/sql-server/sql-server-downloads)
   - Or use SQL Server Developer Edition
   - Alternative: Use Docker with SQL Server image

4. **Git**
   - Download from [git-scm.com](https://git-scm.com/)
   - Verify installation: `git --version`

### Recommended Tools

- **Visual Studio Code** with extensions:
  - C# Dev Kit
  - ES7+ React/Redux/React-Native snippets
  - REST Client
  - SQL Server (mssql)
- **SQL Server Management Studio (SSMS)** or **Azure Data Studio**
- **Postman** for API testing

## Environment Setup

### 1. Clone the Repository

```bash
git clone https://github.com/your-org/online-bookstore.git
cd online-bookstore
```

### 2. Database Setup

#### Option A: Local SQL Server

1. **Create Database**
   ```sql
   CREATE DATABASE OnlineBookstore;
   ```

2. **Update Connection String**
   
   Create `backend/appsettings.Development.json`:
   ```json
   {
     "ConnectionStrings": {
       "DefaultConnection": "Server=localhost;Database=OnlineBookstore;Trusted_Connection=true;TrustServerCertificate=true;"
     },
     "Logging": {
       "LogLevel": {
         "Default": "Information",
         "Microsoft.AspNetCore": "Warning"
       }
     }
   }
   ```

#### Option B: Docker SQL Server

1. **Run SQL Server Container**
   ```bash
   docker run -e "ACCEPT_EULA=Y" -e "SA_PASSWORD=YourStrong@Passw0rd" \
     -p 1433:1433 --name sqlserver \
     -d mcr.microsoft.com/mssql/server:2022-latest
   ```

2. **Update Connection String**
   ```json
   {
     "ConnectionStrings": {
       "DefaultConnection": "Server=localhost,1433;Database=OnlineBookstore;User Id=sa;Password=YourStrong@Passw0rd;TrustServerCertificate=true;"
     }
   }
   ```

### 3. Backend Setup

1. **Navigate to Backend Directory**
   ```bash
   cd backend
   ```

2. **Restore NuGet Packages**
   ```bash
   dotnet restore
   ```

3. **Install Entity Framework Tools**
   ```bash
   dotnet tool install --global dotnet-ef
   ```

4. **Run Database Migrations**
   ```bash
   dotnet ef database update
   ```

5. **Seed Initial Data**
   ```bash
   dotnet run --seed-data
   ```

6. **Run Backend**
   ```bash
   dotnet run
   ```

   The API will be available at:
   - HTTP: http://localhost:5000
   - HTTPS: https://localhost:5001
   - Swagger UI: http://localhost:5000/swagger

### 4. Frontend Setup

1. **Navigate to Frontend Directory**
   ```bash
   cd frontend
   ```

2. **Install Dependencies**
   ```bash
   npm install
   ```

3. **Create Environment File**
   
   Create `frontend/.env.local`:
   ```env
   REACT_APP_API_URL=http://localhost:5000/api
   REACT_APP_ENVIRONMENT=development
   ```

4. **Run Frontend**
   ```bash
   npm start
   ```

   The application will