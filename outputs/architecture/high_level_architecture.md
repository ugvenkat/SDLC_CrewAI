# Online Bookstore System Architecture Document

## 1. Executive Architecture Summary

### 1.1 Overview
The Online Bookstore System is a comprehensive e-commerce platform designed to handle book sales, inventory management, and customer operations. The architecture follows a layered, microservices-inspired approach using .NET backend, React frontend, and SQL Server database, designed for scalability, maintainability, and security.

### 1.2 Key Architectural Principles
- **Separation of Concerns**: Clear separation between presentation, business logic, and data layers
- **Scalability**: Horizontal scaling capabilities with stateless services
- **Security**: Multi-layered security with authentication, authorization, and data protection
- **Maintainability**: Modular design with clear interfaces and dependency injection
- **Performance**: Caching strategies and optimized data access patterns
- **Reliability**: Error handling, logging, and monitoring throughout the system

### 1.3 High-Level Architecture Style
- **Primary Pattern**: Layered Architecture with Service-Oriented principles
- **Secondary Patterns**: Repository pattern, CQRS for complex queries, Event-driven for notifications
- **Deployment**: Cloud-native containerized deployment

## 2. System Context Diagram (C4 Model Level 1)

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                           Online Bookstore System                           │
│                                                                             │
│  ┌─────────────┐    ┌─────────────────────────────────────┐    ┌─────────┐ │
│  │   Customer  │────│                                     │────│  Admin  │ │
│  │             │    │        Online Bookstore            │    │  User   │ │
│  └─────────────┘    │         Application                 │    └─────────┘ │
│                     │                                     │                │
│                     └─────────────────────────────────────┘                │
│                                      │                                     │
│                                      │                                     │
│  ┌─────────────┐    ┌─────────────────────────────────────┐    ┌─────────┐ │
│  │   Payment   │────│           External APIs             │────│  Email  │ │
│  │  Gateway    │    │                                     │    │ Service │ │
│  │  (Mock)     │    └─────────────────────────────────────┘    │ (SMTP)  │ │
│  └─────────────┘                                               └─────────┘ │
└─────────────────────────────────────────────────────────────────────────────┘

External Actors:
- Customer: End users browsing and purchasing books
- Admin User: Staff managing inventory, orders, and system configuration
- Payment Gateway: Mock payment processing service
- Email Service: SMTP service for notifications
```

## 3. Container Diagram (C4 Model Level 2)

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                           Online Bookstore System                           │
│                                                                             │
│  ┌─────────────┐                                             ┌─────────────┐│
│  │   Customer  │                                             │    Admin    ││
│  │             │                                             │    User     ││
│  └──────┬──────┘                                             └──────┬──────┘│
│         │                                                           │       │
│         │ HTTPS/JSON                                    HTTPS/JSON │       │
│         │                                                           │       │
│  ┌──────▼──────┐                                         ┌─────────▼──────┐│
│  │   React     │                                         │     React      ││
│  │  Frontend   │                                         │  Admin Panel   ││
│  │ (Customer)  │                                         │                ││
│  └──────┬──────┘                                         └─────────┬──────┘│
│         │                                                           │       │
│         │ HTTPS/REST API                                HTTPS/REST │       │
│         │                                                    API   │       │
│  ┌──────▼─────────────────────────────────────────────────────────▼──────┐ │
│  │                        .NET Core Web API                              │ │
│  │                         (Backend Services)                            │ │
│  │  ┌─────────────┐ ┌─────────────┐ ┌─────────────┐ ┌─────────────────┐  │ │
│  │  │   User      │ │   Catalog   │ │   Order     │ │   Inventory     │  │ │
│  │  │  Service    │ │   Service   │ │  Service    │ │    Service      │  │ │
│  │  └─────────────┘ └─────────────┘ └─────────────┘ └─────────────────┘  │ │
│  │  ┌─────────────┐ ┌─────────────┐ ┌─────────────┐ ┌─────────────────┐  │ │
│  │  │  Payment    │ │Notification │ │   Cart      │ │    Return       │  │ │
│  │  │  Service    │ │  Service    │ │  Service    │ │   Service       │  │ │
│  │  └─────────────┘ └─────────────┘ └─────────────┘ └─────────────────┘  │ │
│  └──────────────────────────┬─────────────────────────────────────────────┘ │
│                             │                                               │
│                             │ SQL/Entity Framework                          │
│                             │                                               │
│  ┌──────────────────────────▼─────────────────────────────────────────────┐ │
│  │                      SQL Server Database                               │ │
│  │  ┌─────────────┐ ┌─────────────┐ ┌─────────────┐ ┌─────────────────┐  │ │
│  │  │    Users    │ │    Books    │ │   Orders    │ │   Inventory     │  │ │
│  │  │   Schema    │ │   Schema    │ │   Schema    │ │    Schema       │  │ │
│  │  └─────────────┘ └─────────────┘ └─────────────┘ └─────────────────┘  │ │
│  │  ┌─────────────┐ ┌─────────────┐ ┌─────────────┐                     │ │
│  │  │  Payments   │ │    Cart     │ │   Returns   │                     │ │
│  │  │   Schema    │ │   Schema    │ │   Schema    │                     │ │
│  │  └─────────────┘ └─────────────┘ └─────────────┘                     │ │
│  └─────────────────────────────────────────────────────────────────────────┘ │
│                                                                             │
│  ┌─────────────┐                                             ┌─────────────┐│
│  │   Mock      │                                             │    SMTP     ││
│  │  Payment    │◄────────────────────────────────────────────┤   Email     ││
│  │  Gateway    │              External API Calls            │   Service   ││
│  └─────────────┘                                             └─────────────┘│
└─────────────────────────────────────────────────────────────────────────────┘
```

## 4. Component Architecture for Each Layer

### 4.1 Frontend Layer (React)

#### 4.1.1 Customer Frontend Components
```
┌─────────────────────────────────────────────────────────────┐
│                    React Customer App                       │
├─────────────────────────────────────────────────────────────┤
│  Presentation Layer                                         │
│  ┌─────────────┐ ┌─────────────┐ ┌─────────────────────────┐│
│  │    Auth     │ │   Product   │ │        Shopping         ││
│  │ Components  │ │ Components  │ │    Cart Components      ││
│  │             │ │             │ │                         ││
│  │ - Login     │ │ - BookList  │ │ - CartView              ││
│  │ - Register  │ │ - BookCard  │ │ - CartItem              ││
│  │ - Profile   │ │ - Search    │ │ - Checkout              ││
│  └─────────────┘ └─────────────┘ └─────────────────────────┘│
│                                                             │
│  ┌─────────────┐ ┌─────────────┐ ┌─────────────────────────┐│
│  │   Order     │ │   Payment   │ │       Common            ││
│  │ Components  │ │ Components  │ │     Components          ││
│  │             │ │             │ │                         ││
│  │ - OrderList │ │ - PaymentForm│ │ - Header               ││
│  │ - OrderCard │ │ - CardInput  │ │ - Footer               ││
│  │ - Returns   │ │ - Billing   │ │ - Navigation           ││
│  └─────────────┘ └─────────────┘ └─────────────────────────┘│
├─────────────────────────────────────────────────────────────┤
│  State Management (Redux/Context)                          │
│  ┌─────────────┐ ┌─────────────┐ ┌─────────────────────────┐│
│  │    Auth     │ │   Product   │ │        Cart             ││
│  │   Store     │ │   Store     │ │       Store             ││
│  └─────────────┘ └─────────────┘ └─────────────────────────┘│
├─────────────────────────────────────────────────────────────┤
│  Service Layer                                             │
│  ┌─────────────┐ ┌─────────────┐ ┌─────────────────────────┐│
│  │    API      │ │   HTTP      │ │      Utility            ││
│  │  Services   │ │  Client     │ │     Services            ││
│  │             │ │             │ │                         ││
│  │ - AuthAPI   │ │ - Axios     │ │ - Validation           ││
│  │ - BookAPI   │ │ - Interceptor│ │ - Formatting           ││
│  │ - OrderAPI  │ │ - ErrorHandler│ │ - LocalStorage        ││
│  └─────────────┘ └─────────────┘ └─────────────────────────┘│
└─────────────────────────────────────────────────────────────┘
```

#### 4.1.2 Admin Frontend Components
```
┌─────────────────────────────────────────────────────────────┐
│                    React Admin Panel                        │
├─────────────────────────────────────────────────────────────┤
│  Admin Components                                           │
│  ┌─────────────┐ ┌─────────────┐ ┌─────────────────────────┐│
│  │  Inventory  │ │    Order    │ │        User             ││
│  │ Management  │ │ Management  │ │     Management          ││
│  │             │ │             │ │                         ││
│  │ - BookForm  │ │ - OrderList │ │ - UserList             ││
│  │ - BookTable │ │ - OrderView │ │ - UserDetails          ││
│  │ - StockMgmt │ │ - StatusUpd │ │ - RoleManagement       ││
│  └─────────────┘ └─────────────┘ └─────────────────────────┘│
│                                                             │
│  ┌─────────────┐ ┌─────────────┐ ┌─────────────────────────┐│
│  │  Analytics  │ │   Return    │ │      Settings           ││
│  │ Dashboard   │ │ Management  │ │     Management          ││
│  │             │ │             │ │                         ││
│  │ - SalesChart│ │ - ReturnList│ │ - SystemConfig         ││
│  │ - Reports   │ │ - RefundProc│ │ - EmailTemplates       ││
│  │ - KPIs      │ │ - Analytics │ │ - PaymentConfig        ││
│  └─────────────┘ └─────────────┘ └─────────────────────────┘│
└─────────────────────────────────────────────────────────────┘
```

### 4.2 Backend Layer (.NET Core)

#### 4.2.1 API Layer
```
┌─────────────────────────────────────────────────────────────┐
│                    .NET Core Web API                        │
├─────────────────────────────────────────────────────────────┤
│  Controllers Layer                                          │
│  ┌─────────────┐ ┌─────────────┐ ┌─────────────────────────┐│
│  │    Auth     │ │   Books     │ │        Orders           ││
│  │ Controller  │ │ Controller  │ │      Controller         ││
│  │             │ │             │ │                         ││
│  │ - Login     │ │ - GetBooks  │ │ - CreateOrder          ││
│  │ - Register  │ │ - SearchBooks│ │ - GetOrders           ││
│  │ - RefreshToken│ - GetBook   │ │ - UpdateOrderStatus    ││
│  └─────────────┘ └─────────────┘ └─────────────────────────┘│
│                                                             │
│  ┌─────────────┐ ┌─────────────┐ ┌─────────────────────────┐│
│  │    Cart     │ │   Payment   │ │       Admin             ││
│  │ Controller  │ │ Controller  │ │     Controller          ││
│  │             │ │             │ │                         ││
│  │ - AddToCart │ │ - ProcessPay│ │ - ManageInventory      ││
│  │ - UpdateCart│ │ - ValidateCard│ - ManageUsers          ││
│  │ - GetCart   │ │ - GetPaymentHist│ - SystemReports      ││
│  └─────────────┘ └─────────────┘ └─────────────────────────┘│
├─────────────────────────────────────────────────────────────┤
│  Middleware                                                 │
│  ┌─────────────┐ ┌─────────────┐ ┌─────────────────────────┐│
│  │    Auth     │ │   Error     │ │       Logging           ││
│  │ Middleware  │ │ Handling    │ │     Middleware          ││
│  │             │ │ Middleware  │ │                         ││
│  │ - JWT Valid │ │ - Exception │ │ - Request Logging      ││
│  │ - Role Check│ │ - GlobalErr │ │ - Performance Metrics  ││
│  └─────────────┘ └─────────────┘ └─────────────────────────┘│
└─────────────────────────────────────────────────────────────┘
```

#### 4.2.2 Business Logic Layer
```
┌─────────────────────────────────────────────────────────────┐
│                    Business Logic Layer                     │
├─────────────────────────────────────────────────────────────┤
│  Services                                                   │
│  ┌─────────────┐ ┌─────────────┐ ┌─────────────────────────┐│
│  │    User     │ │   Catalog   │ │        Order            ││
│  │  Service    │ │  Service    │ │       Service           ││
│  │             │ │             │ │                         ││
│  │ - Register  │ │ - SearchBooks│ │ - CreateOrder          ││
│  │ - Authenticate│ - GetBookDetails│ - CalculateTotal      ││
│  │ - UpdateProfile│ - ManageInventory│ - ProcessOrder      ││
│  │ - ManageAddr│ │ - CategoryMgmt│ │ - OrderTracking       ││
│  └─────────────┘ └─────────────┘ └─────────────────────────┘│
│                                                             │
│  ┌─────────────┐ ┌─────────────┐ ┌─────────────────────────┐│
│  │  Payment    │ │    Cart     │ │     Notification        ││
│  │  Service    │ │  Service    │ │       Service           ││
│  │             │ │             │ │                         ││
│  │ - ProcessPay│ │ - AddItem   │ │ - SendOrderConfirm     ││
│  │ - ValidateCard│ - UpdateQty │ │ - SendShippingUpdate   ││
│  │ - HandleRefund│ - ClearCart │ │ - SendReturnConfirm    ││
│  └─────────────┘ └─────────────┘ └─────────────────────────┘│
│                                                             │
│  ┌─────────────┐ ┌─────────────┐                           │
│  │  Inventory  │ │   Return    │                           │
│  │  Service    │ │  Service    │                           │
│  │             │ │             │                           │
│  │ - StockCheck│ │ - ProcessReturn                        │
│  │ - UpdateStock│ │ - CalculateRefund                     │
│  │ - LowStockAlert│ - UpdateInventory                     │
│  └─────────────┘ └─────────────┘                           │
├─────────────────────────────────────────────────────────────┤
│  Domain Models                                              │
│  ┌─────────────┐ ┌─────────────┐ ┌─────────────────────────┐│
│  │    User     │ │    Book     │ │        Order            ││
│  │   Models    │ │   Models    │ │       Models            ││
│  │             │ │             │ │                         ││
│  │ - User      │ │ - Book      │ │ - Order                ││
│  │ - UserProfile│ │ - Category  │ │ - OrderItem            ││
│  │ - Address   │ │ - Author    │ │ - OrderStatus          ││
│  │ - Role      │ │ - Publisher │ │ - Payment              ││
│  └─────────────┘ └─────────────┘ └─────────────────────────┘│
└─────────────────────────────────────────────────────────────┘
```

#### 4.2.3 Data Access Layer
```
┌─────────────────────────────────────────────────────────────┐
│                    Data Access Layer                        │
├─────────────────────────────────────────────────────────────┤
│  Repository Pattern                                         │
│  ┌─────────────┐ ┌─────────────┐ ┌─────────────────────────┐│
│  │    User     │ │    Book     │ │        Order            ││
│  │ Repository  │ │ Repository  │ │     Repository          ││
│  │             │ │             │ │                         ││
│  │ - GetById   │ │ - GetAll    │ │ - Create               ││
│  │ - Create    │ │ - Search    │ │ - GetByUser            ││
│  │ - Update    │ │ - GetByISBN │ │ - GetById              ││
│  │ - Delete    │ │ - UpdateStock│ │ - UpdateStatus         ││
│  └─────────────┘ └─────────────┘ └─────────────────────────┘│
│                                                             │
│  ┌─────────────┐ ┌─────────────┐ ┌─────────────────────────┐│
│  │   Payment   │ │    Cart     │ │       Return            ││
│  │ Repository  │ │ Repository  │ │     Repository          ││
│  │             │ │             │ │                         ││
│  │ - SavePayment│ │ - GetByUser │ │ - Create               ││
│  │ - GetHistory│ │ - AddItem   │ │ - GetByOrder           ││
│  │ - ProcessRefund│ - UpdateItem│ │ - UpdateStatus         ││
│  └─────────────┘ └─────────────┘ └─────────────────────────┘│
├─────────────────────────────────────────────────────────────┤
│  Entity Framework DbContext                                 │
│  ┌─────────────────────────────────────────────────────────┐│
│  │                BookstoreDbContext                       ││
│  │                                                         ││
│  │  DbSets:                                               ││
│  │  - Users, UserProfiles, Addresses                     ││
│  │  - Books, Categories, Authors, Publishers              ││
│  │  - Orders, OrderItems, Payments                       ││
│  │  - CartItems, Returns, Inventory                      ││
│  │                                                         ││
│  │  Configurations:                                       ││
│  │  - Entity Mappings                                     ││
│  │  - Relationships                                       ││
│  │  - Constraints                                         ││
│  └─────────────────────────────────────────────────────────┘│
└─────────────────────────────────────────────────────────────┘
```

### 4.3 Database Layer (SQL Server)

#### 4.3.1 Database Schema Design
```
┌─────────────────────────────────────────────────────────────┐
│                    SQL Server Database                      │
├─────────────────────────────────────────────────────────────┤
│  User Management Schema                                     │
│  ┌─────────────┐ ┌─────────────┐ ┌─────────────────────────┐│
│  │    Users    │ │UserProfiles │ │       Addresses         ││
│  │             │ │             │ │                         ││
│  │ - UserId(PK)│ │ - ProfileId │ │ - AddressId(PK)        ││
│  │ - Email     │ │ - UserId(FK)│ │ - UserId(FK)           ││
│  │ - Password  │ │ - FirstName │ │ - Street               ││
│  │ - Role      │ │ - LastName  │ │ - City                 ││
│  │ - CreatedAt │ │ - Phone     │ │ - State                ││
│  │ - IsActive  │ │ - DateOfBirth│ │ - ZipCode             ││
│  └─────────────┘ └─────────────┘ └─────────────────────────┘│
│                                                             │
│  Catalog Management Schema                                  │
│  ┌─────────────┐ ┌─────────────┐ ┌─────────────────────────┐│
│  │    Books    │ │ Categories  │ │       Authors           ││
│  │             │ │             │ │                         ││
│  │ - BookId(PK)│ │ - CategoryId│ │ - AuthorId(PK)         ││
│  │ - ISBN      │ │ - Name      │ │ - FirstName            ││
│  │ - Title     │ │ - Description│ │ - LastName             ││
│  │ - AuthorId  │ │ - ParentId  │ │ - Biography            ││
│  │ - CategoryId│ │ - IsActive  │ │ - BirthDate            ││
│  │ - Price     │ └─────────────┘ └─────────────────────────┘│
│  │ - Stock     │                                           │
│  │ - Description│ ┌─────────────────────────────────────────┐│
│  │ - PublishDate│ │           Publishers                    ││
│  │ - IsActive  │ │                                         ││
│  └─────────────┘ │ - PublisherId(PK)                      ││
│                  │ - Name                                  ││
│                  │ - Address                               ││
│                  │ - ContactInfo                           ││
│                  └─────────────────────────────────────────┘│
├─────────────────────────────────────────────────────────────┤
│  Order Management Schema                                    │
│  ┌─────────────┐ ┌─────────────┐ ┌─────────────────────────┐│
│  │   Orders    │ │ OrderItems  │ │       Payments          ││
│  │             │ │             │ │                         ││
│  │ - OrderId(PK)│ │ - ItemId(PK)│ │ - PaymentId(PK)        ││
│  │ - UserId(FK)│ │ - OrderId(FK)│ │ - OrderId(FK)          ││
│  │ - OrderDate │ │ - BookId(FK)│ │ - Amount               ││
│  │ - Status    │ │ - Quantity  │ │ - PaymentMethod        ││
│  │ - TotalAmount│ │ - UnitPrice │ │ - TransactionId        ││
│  │ - ShippingAddr│ │ - Subtotal │ │ - Status               ││
│  │ - TrackingNo│ └─────────────┘ │ - ProcessedAt          ││
│  └─────────────┘                 └─────────────────────────┘│
│                                                             │
│  ┌─────────────┐ ┌─────────────┐                           │
│  │  CartItems  │ │   Returns   │                           │
│  │             │ │             │                           │
│  │ - CartId(PK)│ │ - ReturnId  │                           │
│  │ - UserId(FK)│ │ - OrderId(FK)                          │
│  │ - BookId(FK)│ │ - Reason    │                           │
│  │ - Quantity  │ │ - Status    │                           │
│  │ - AddedAt   │ │ - RequestDate                          │
│  └─────────────┘ │ - RefundAmount                         │
│                  └─────────────┘                           │
└─────────────────────────────────────────────────────────────┘
```

## 5. Data Flow Diagrams for Key Use Cases

### 5.1 User Registration Flow
```
┌─────────────┐    ┌─────────────┐    ┌─────────────┐    ┌─────────────┐
│   React     │    │    API      │    │  Business   │    │  Database   │
│  Frontend   │    │ Controller  │    │   Logic     │    │             │
└──────┬──────┘    └──────┬──────┘    └──────┬──────┘    └──────┬──────┘
       │                  │                  │                  │
       │ POST /register   │                  │                  │
       ├─────────────────►│                  │                  │
       │ {email,password} │                  │                  │
       │                  │ ValidateUser()   │                  │
       │                  ├─────────────────►│                  │
       │                  │                  │ CheckEmailExists │
       │                  │                  ├─────────────────►│
       │                  │                  │ ◄─────────────────┤
       │                  │                  │ HashPassword()   │
       │                  │                  │ CreateUser()     │
       │                  │                  ├─────────────────►│
       │                  │                  │ ◄─────────────────┤
       │                  │ ◄─────────────────┤                  │
       │                  │ GenerateJWT()    │                  │
       │                  ├─────────────────►│                  │
       │ ◄─────────────────┤ ◄─────────────────┤                  │
       │ {token, user}    │                  │                  │
       │                  │                  │                  │
```

### 5.2 Book Search and Purchase Flow
```
┌─────────────┐    ┌─────────────┐    ┌─────────────┐    ┌─────────────┐
│   React     │    │    API      │    │  Business   │    │  Database   │
│  Frontend   │    │ Controller  │    │   Logic     │    │             │
└──────┬──────┘    └──────┬──────┘    └──────┬──────┘    └──────┬──────┘
       │                  │                  │                  │
       │ GET /books/search│                  │                  │
       ├─────────────────►│                  │                  │
       │ ?query=title     │                  │                  │
       │                  │ SearchBooks()    │                  │
       │                  ├─────────────────►│                  │
       │                  │                  │ ExecuteSearch()  │
       │                  │                  ├─────────────────►│
       │                  │                  │ ◄─────────────────┤
       │                  │ ◄─────────────────┤ BookResults[]    │
       │ ◄─────────────────┤                  │                  │
       │ BookResults[]    │                  │                  │
       │                  │                  │                  │
       │ POST /cart/add   │                  │                  │
       ├─────────────────►│                  │                  │
       │ {bookId, qty}    │                  │                  │
       │                  │ AddToCart()      │                  │
       │                  ├─────────────────►│                  │
       │                  │                  │ CheckStock()     │
       │                  │                  ├─────────────────►│
       │                  │                  │ ◄─────────────────┤
       │                  │                  │ SaveCartItem()   │