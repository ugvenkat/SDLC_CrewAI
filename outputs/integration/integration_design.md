# Comprehensive Integration Architecture for Online Bookstore System

## 1. Integration Architecture Overview

### 1.1 System Architecture Diagram

```
┌─────────────────┐    ┌─────────────────┐    ┌─────────────────┐
│   React SPA     │    │  API Gateway    │    │  .NET Core API  │
│                 │◄──►│   (Ocelot)      │◄──►│                 │
│ - User Portal   │    │                 │    │ - Business Logic│
│ - Admin Panel   │    │ - Rate Limiting │    │ - Data Access   │
│                 │    │ - Auth          │    │ - Validation    │
└─────────────────┘    │ - CORS          │    └─────────────────┘
                       │ - Load Balancing│              │
                       └─────────────────┘              │
                                                        │
┌─────────────────┐    ┌─────────────────┐              │
│  Message Queue  │    │   SQL Server    │              │
│   (RabbitMQ)    │◄───┤                 │◄─────────────┘
│                 │    │ - Books         │
│ - Order Events  │    │ - Users         │
│ - Email Queue   │    │ - Orders        │
│ - Inventory     │    │ - Inventory     │
└─────────────────┘    └─────────────────┘
         │
         ▼
┌─────────────────┐    ┌─────────────────┐
│ Email Service   │    │ Payment Service │
│   (SendGrid)    │    │    (Mock)       │
│                 │    │                 │
└─────────────────┘    └─────────────────┘
```

### 1.2 Integration Layers

1. **Presentation Layer**: React SPA with responsive design
2. **API Gateway Layer**: Ocelot for routing, authentication, and cross-cutting concerns
3. **Application Layer**: .NET Core Web API with business logic
4. **Data Layer**: SQL Server with Entity Framework Core
5. **Message Layer**: RabbitMQ for asynchronous processing
6. **External Services**: Payment gateway, email service

## 2. API Contract Specifications

### 2.1 Authentication APIs

#### POST /api/auth/register
```json
{
  "request": {
    "email": "string",
    "password": "string",
    "firstName": "string",
    "lastName": "string",
    "phoneNumber": "string"
  },
  "response": {
    "success": true,
    "data": {
      "userId": "guid",
      "email": "string",
      "firstName": "string",
      "lastName": "string",
      "token": "string",
      "refreshToken": "string",
      "expiresAt": "datetime"
    },
    "message": "Registration successful"
  },
  "errors": {
    "400": {
      "success": false,
      "errors": [
        {
          "field": "email",
          "message": "Email already exists"
        }
      ]
    }
  }
}
```

#### POST /api/auth/login
```json
{
  "request": {
    "email": "string",
    "password": "string"
  },
  "response": {
    "success": true,
    "data": {
      "userId": "guid",
      "email": "string",
      "firstName": "string",
      "lastName": "string",
      "role": "string",
      "token": "string",
      "refreshToken": "string",
      "expiresAt": "datetime"
    }
  }
}
```

#### POST /api/auth/refresh
```json
{
  "request": {
    "refreshToken": "string"
  },
  "response": {
    "success": true,
    "data": {
      "token": "string",
      "refreshToken": "string",
      "expiresAt": "datetime"
    }
  }
}
```

### 2.2 Book Management APIs

#### GET /api/books/search
```json
{
  "queryParameters": {
    "query": "string",
    "author": "string",
    "title": "string",
    "isbn": "string",
    "publisher": "string",
    "category": "string",
    "minPrice": "decimal",
    "maxPrice": "decimal",
    "page": "int",
    "pageSize": "int",
    "sortBy": "string",
    "sortOrder": "asc|desc"
  },
  "response": {
    "success": true,
    "data": {
      "books": [
        {
          "id": "guid",
          "title": "string",
          "author": "string",
          "isbn": "string",
          "publisher": "string",
          "category": "string",
          "price": "decimal",
          "description": "string",
          "imageUrl": "string",
          "stockQuantity": "int",
          "publicationDate": "datetime",
          "rating": "decimal",
          "reviewCount": "int"
        }
      ],
      "totalCount": "int",
      "page": "int",
      "pageSize": "int",
      "totalPages": "int"
    }
  }
}
```

#### GET /api/books/{id}
```json
{
  "response": {
    "success": true,
    "data": {
      "id": "guid",
      "title": "string",
      "author": "string",
      "isbn": "string",
      "publisher": "string",
      "category": "string",
      "price": "decimal",
      "description": "string",
      "imageUrl": "string",
      "stockQuantity": "int",
      "publicationDate": "datetime",
      "rating": "decimal",
      "reviewCount": "int",
      "reviews": [
        {
          "id": "guid",
          "userId": "guid",
          "userName": "string",
          "rating": "int",
          "comment": "string",
          "createdAt": "datetime"
        }
      ]
    }
  }
}
```

#### POST /api/admin/books (Admin Only)
```json
{
  "request": {
    "title": "string",
    "author": "string",
    "isbn": "string",
    "publisher": "string",
    "category": "string",
    "price": "decimal",
    "description": "string",
    "imageUrl": "string",
    "stockQuantity": "int",
    "publicationDate": "datetime"
  },
  "response": {
    "success": true,
    "data": {
      "id": "guid",
      "title": "string",
      "author": "string",
      "isbn": "string",
      "publisher": "string",
      "category": "string",
      "price": "decimal",
      "description": "string",
      "imageUrl": "string",
      "stockQuantity": "int",
      "publicationDate": "datetime",
      "createdAt": "datetime"
    }
  }
}
```

### 2.3 Shopping Cart APIs

#### GET /api/cart
```json
{
  "response": {
    "success": true,
    "data": {
      "id": "guid",
      "userId": "guid",
      "items": [
        {
          "id": "guid",
          "bookId": "guid",
          "book": {
            "id": "guid",
            "title": "string",
            "author": "string",
            "price": "decimal",
            "imageUrl": "string",
            "stockQuantity": "int"
          },
          "quantity": "int",
          "unitPrice": "decimal",
          "totalPrice": "decimal"
        }
      ],
      "totalItems": "int",
      "totalAmount": "decimal",
      "updatedAt": "datetime"
    }
  }
}
```

#### POST /api/cart/items
```json
{
  "request": {
    "bookId": "guid",
    "quantity": "int"
  },
  "response": {
    "success": true,
    "data": {
      "id": "guid",
      "bookId": "guid",
      "quantity": "int",
      "unitPrice": "decimal",
      "totalPrice": "decimal"
    }
  }
}
```

#### PUT /api/cart/items/{itemId}
```json
{
  "request": {
    "quantity": "int"
  },
  "response": {
    "success": true,
    "data": {
      "id": "guid",
      "quantity": "int",
      "totalPrice": "decimal"
    }
  }
}
```

### 2.4 Order Management APIs

#### POST /api/orders
```json
{
  "request": {
    "shippingAddress": {
      "firstName": "string",
      "lastName": "string",
      "addressLine1": "string",
      "addressLine2": "string",
      "city": "string",
      "state": "string",
      "zipCode": "string",
      "country": "string",
      "phoneNumber": "string"
    },
    "billingAddress": {
      "firstName": "string",
      "lastName": "string",
      "addressLine1": "string",
      "addressLine2": "string",
      "city": "string",
      "state": "string",
      "zipCode": "string",
      "country": "string",
      "phoneNumber": "string"
    },
    "paymentMethod": {
      "type": "CreditCard",
      "cardNumber": "string",
      "expiryMonth": "int",
      "expiryYear": "int",
      "cvv": "string",
      "cardHolderName": "string"
    }
  },
  "response": {
    "success": true,
    "data": {
      "orderId": "guid",
      "orderNumber": "string",
      "status": "Pending",
      "totalAmount": "decimal",
      "estimatedDelivery": "datetime",
      "paymentStatus": "Processing"
    }
  }
}
```

#### GET /api/orders
```json
{
  "queryParameters": {
    "page": "int",
    "pageSize": "int",
    "status": "string",
    "fromDate": "datetime",
    "toDate": "datetime"
  },
  "response": {
    "success": true,
    "data": {
      "orders": [
        {
          "id": "guid",
          "orderNumber": "string",
          "orderDate": "datetime",
          "status": "string",
          "totalAmount": "decimal",
          "itemCount": "int",
          "estimatedDelivery": "datetime"
        }
      ],
      "totalCount": "int",
      "page": "int",
      "pageSize": "int"
    }
  }
}
```

#### GET /api/orders/{id}
```json
{
  "response": {
    "success": true,
    "data": {
      "id": "guid",
      "orderNumber": "string",
      "orderDate": "datetime",
      "status": "string",
      "paymentStatus": "string",
      "totalAmount": "decimal",
      "shippingAmount": "decimal",
      "taxAmount": "decimal",
      "items": [
        {
          "id": "guid",
          "bookId": "guid",
          "book": {
            "title": "string",
            "author": "string",
            "isbn": "string",
            "imageUrl": "string"
          },
          "quantity": "int",
          "unitPrice": "decimal",
          "totalPrice": "decimal"
        }
      ],
      "shippingAddress": {
        "firstName": "string",
        "lastName": "string",
        "addressLine1": "string",
        "addressLine2": "string",
        "city": "string",
        "state": "string",
        "zipCode": "string",
        "country": "string",
        "phoneNumber": "string"
      },
      "trackingNumber": "string",
      "estimatedDelivery": "datetime",
      "actualDelivery": "datetime"
    }
  }
}
```

### 2.5 User Profile APIs

#### GET /api/users/profile
```json
{
  "response": {
    "success": true,
    "data": {
      "id": "guid",
      "email": "string",
      "firstName": "string",
      "lastName": "string",
      "phoneNumber": "string",
      "dateOfBirth": "datetime",
      "addresses": [
        {
          "id": "guid",
          "type": "Shipping|Billing",
          "firstName": "string",
          "lastName": "string",
          "addressLine1": "string",
          "addressLine2": "string",
          "city": "string",
          "state": "string",
          "zipCode": "string",
          "country": "string",
          "phoneNumber": "string",
          "isDefault": "boolean"
        }
      ],
      "preferences": {
        "emailNotifications": "boolean",
        "smsNotifications": "boolean",
        "marketingEmails": "boolean"
      }
    }
  }
}
```

#### PUT /api/users/profile
```json
{
  "request": {
    "firstName": "string",
    "lastName": "string",
    "phoneNumber": "string",
    "dateOfBirth": "datetime",
    "preferences": {
      "emailNotifications": "boolean",
      "smsNotifications": "boolean",
      "marketingEmails": "boolean"
    }
  },
  "response": {
    "success": true,
    "data": {
      "id": "guid",
      "firstName": "string",
      "lastName": "string",
      "phoneNumber": "string",
      "dateOfBirth": "datetime",
      "updatedAt": "datetime"
    }
  }
}
```

### 2.6 Return and Refund APIs

#### POST /api/returns
```json
{
  "request": {
    "orderId": "guid",
    "items": [
      {
        "orderItemId": "guid",
        "quantity": "int",
        "reason": "string",
        "condition": "string"
      }
    ],
    "reason": "string",
    "comments": "string"
  },
  "response": {
    "success": true,
    "data": {
      "returnId": "guid",
      "returnNumber": "string",
      "status": "Requested",
      "estimatedRefundAmount": "decimal",
      "returnShippingLabel": "string"
    }
  }
}
```

#### GET /api/returns
```json
{
  "response": {
    "success": true,
    "data": {
      "returns": [
        {
          "id": "guid",
          "returnNumber": "string",
          "orderId": "guid",
          "orderNumber": "string",
          "requestDate": "datetime",
          "status": "string",
          "refundAmount": "decimal",
          "reason": "string"
        }
      ]
    }
  }
}
```

## 3. Authentication Token Flow

### 3.1 JWT Token Structure
```json
{
  "header": {
    "alg": "HS256",
    "typ": "JWT"
  },
  "payload": {
    "sub": "user-id",
    "email": "user@example.com",
    "role": "Customer|Admin",
    "firstName": "string",
    "lastName": "string",
    "iat": 1234567890,
    "exp": 1234567890,
    "jti": "token-id"
  }
}
```

### 3.2 Authentication Flow Sequence

```mermaid
sequenceDiagram
    participant C as Client
    participant G as API Gateway
    participant A as Auth Service
    participant D as Database
    
    C->>G: POST /api/auth/login
    G->>A: Forward login request
    A->>D: Validate credentials
    D-->>A: User data
    A->>A: Generate JWT + Refresh Token
    A->>D: Store refresh token
    A-->>G: Return tokens
    G-->>C: Return tokens + user data
    
    Note over C: Store tokens securely
    
    C->>G: API Request with JWT
    G->>G: Validate JWT
    alt JWT Valid
        G->>A: Forward request
        A-->>G: Response
        G-->>C: Response
    else JWT Expired
        G-->>C: 401 Unauthorized
        C->>G: POST /api/auth/refresh
        G->>A: Validate refresh token
        A->>A: Generate new JWT
        A-->>G: New JWT
        G-->>C: New JWT
    end
```

### 3.3 Token Configuration
```csharp
// JWT Configuration
public class JwtSettings
{
    public string SecretKey { get; set; }
    public string Issuer { get; set; }
    public string Audience { get; set; }
    public int AccessTokenExpirationMinutes { get; set; } = 15;
    public int RefreshTokenExpirationDays { get; set; } = 7;
}

// Token Generation
public class TokenService
{
    public TokenResponse GenerateTokens(User user)
    {
        var accessToken = GenerateAccessToken(user);
        var refreshToken = GenerateRefreshToken();
        
        return new TokenResponse
        {
            AccessToken = accessToken,
            RefreshToken = refreshToken,
            ExpiresAt = DateTime.UtcNow.AddMinutes(_jwtSettings.AccessTokenExpirationMinutes)
        };
    }
}
```

## 4. Error Handling and Retry Strategies

### 4.1 Global Error Response Format
```json
{
  "success": false,
  "error": {
    "code": "string",
    "message": "string",
    "details": "string",
    "timestamp": "datetime",
    "traceId": "string"
  },
  "errors": [
    {
      "field": "string",
      "message": "string",
      "code": "string"
    }
  ]
}
```

### 4.2 Error Categories and Codes
```csharp
public static class ErrorCodes
{
    // Authentication Errors (1000-1099)
    public const string INVALID_CREDENTIALS = "AUTH_1001";
    public const string TOKEN_EXPIRED = "AUTH_1002";
    public const string INSUFFICIENT_PERMISSIONS = "AUTH_1003";
    
    // Validation Errors (2000-2099)
    public const string REQUIRED_FIELD_MISSING = "VAL_2001";
    public const string INVALID_FORMAT = "VAL_2002";
    public const string DUPLICATE_ENTRY = "VAL_2003";
    
    // Business Logic Errors (3000-3099)
    public const string INSUFFICIENT_STOCK = "BUS_3001";
    public const string ORDER_NOT_CANCELLABLE = "BUS_3002";
    public const string PAYMENT_FAILED = "BUS_3003";
    
    // System Errors (5000-5099)
    public const string DATABASE_ERROR = "SYS_5001";
    public const string EXTERNAL_SERVICE_ERROR = "SYS_5002";
    public const string RATE_LIMIT_EXCEEDED = "SYS_5003";
}
```

### 4.3 Retry Strategy Configuration
```csharp
public class RetryPolicyConfiguration
{
    public class HttpRetryPolicy
    {
        public int MaxRetries { get; set; } = 3;
        public TimeSpan InitialDelay { get; set; } = TimeSpan.FromSeconds(1);
        public TimeSpan MaxDelay { get; set; } = TimeSpan.FromSeconds(30);
        public double BackoffMultiplier { get; set; } = 2.0;
        public int[] RetryableStatusCodes { get; set; } = { 408, 429, 500, 502, 503, 504 };
    }
    
    public class DatabaseRetryPolicy
    {
        public int MaxRetries { get; set; } = 3;
        public TimeSpan InitialDelay { get; set; } = TimeSpan.FromMilliseconds(100);
        public TimeSpan MaxDelay { get; set; } = TimeSpan.FromSeconds(5);
        public double BackoffMultiplier { get; set; } = 2.0;
    }
    
    public class MessageQueueRetryPolicy
    {
        public int MaxRetries { get; set; } = 5;
        public TimeSpan InitialDelay { get; set; } = TimeSpan.FromSeconds(5);
        public TimeSpan MaxDelay { get; set; } = TimeSpan.FromMinutes(5);
        public double BackoffMultiplier { get; set; } = 2.0;
    }
}
```

### 4.4 Circuit Breaker Configuration
```csharp
public class CircuitBreakerSettings
{
    public int FailureThreshold { get; set; } = 5;
    public TimeSpan OpenTimeout { get; set; } = TimeSpan.FromMinutes(1);
    public int SuccessThreshold { get; set; } = 3;
    public TimeSpan SamplingDuration { get; set; } = TimeSpan.FromSeconds(30);
}
```

## 5. Message Queue Design

### 5.1 RabbitMQ Exchange and Queue Configuration

```yaml
# RabbitMQ Configuration
exchanges:
  - name: bookstore.events
    type: topic
    durable: true
    
  - name: bookstore.deadletter
    type: direct
    durable: true

queues:
  - name: order.created
    exchange: bookstore.events
    routing_key: order.created
    durable: true
    arguments:
      x-dead-letter-exchange: bookstore.deadletter
      x-dead-letter-routing-key: order.created.failed
      x-message-ttl: 300000
      
  - name: order.payment.processed
    exchange: bookstore.events
    routing_key: order.payment.processed
    durable: true
    
  - name: inventory.updated
    exchange: bookstore.events
    routing_key: inventory.updated
    durable: true
    
  - name: email.notifications
    exchange: bookstore.events
    routing_key: email.*
    durable: true
    
  - name: order.shipped
    exchange: bookstore.events
    routing_key: order.shipped
    durable: true
```

### 5.2 Message Schemas

#### Order Created Event
```json
{
  "eventType": "OrderCreated",
  "eventId": "guid",
  "timestamp": "datetime",
  "version": "1.0",
  "data": {
    "orderId": "guid",
    "userId": "guid",
    "orderNumber": "string",
    "totalAmount": "decimal",
    "items": [
      {
        "bookId": "guid",
        "quantity": "int",
        "unitPrice": "decimal"
      }
    ],
    "shippingAddress": {
      "firstName": "string",
      "lastName": "string",
      "addressLine1": "string",
      "city": "string",
      "state": "string",
      "zipCode": "string",
      "country": "string"
    }
  }
}
```

#### Payment Processed Event
```json
{
  "eventType": "PaymentProcessed",
  "eventId": "guid",
  "timestamp": "datetime",
  "version": "1.0",
  "data": {
    "orderId": "guid",
    "paymentId": "guid",
    "amount": "decimal",
    "status": "Success|Failed",
    "transactionId": "string",
    "paymentMethod": "string"
  }
}
```

#### Inventory Updated Event
```json
{
  "eventType": "InventoryUpdated",
  "eventId": "guid",
  "timestamp": "datetime",
  "version": "1.0",
  "data": {
    "bookId": "guid",
    "previousQuantity": "int",
    "newQuantity": "int",
    "reason": "Sale|Restock|Adjustment",
    "orderId": "guid"
  }
}
```

#### Email Notification Event
```json
{
  "eventType": "EmailNotification",
  "eventId": "guid",
  "timestamp": "datetime",
  "version": "1.0",
  "data": {
    "to": "string",
    "templateId": "string",
    "templateData": {
      "customerName": "string",
      "orderNumber": "string",
      "totalAmount": "decimal",
      "items": []
    },
    "priority": "High|Normal|Low"
  }
}
```

### 5.3 Message Processing Flow

```mermaid
sequenceDiagram
    participant O as Order Service
    participant MQ as RabbitMQ
    participant P as Payment Service
    participant I as Inventory Service
    participant E as Email Service
    
    O->>MQ: Publish OrderCreated
    MQ->>P: Consume OrderCreated
    P->>P: Process Payment
    P->>MQ: Publish PaymentProcessed
    
    MQ->>I: Consume PaymentProcessed
    I->>I: Update Inventory
    I->>MQ: Publish InventoryUpdated
    
    MQ->>E: Consume PaymentProcessed
    E->>E: Send Order Confirmation Email
    
    MQ->>O: Consume PaymentProcessed
    O->>O: Update Order Status
    O->>MQ: Publish OrderConfirmed
```

## 6. Third-Party Integrations

### 6.1 Mock Payment Service Integration

#### Payment Service Configuration
```csharp
public class MockPaymentServiceSettings
{
    public string BaseUrl { get; set; } = "https://mock-payment-api.local";
    public string ApiKey { get; set; }
    public int TimeoutSeconds { get; set; } = 30;
    public bool EnableRetries { get; set; } = true;
    public int MaxRetries { get; set; } = 3;
}
```

#### Payment Request/Response
```json
{
  "request": {
    "amount": "decimal",
    "currency": "USD",
    "paymentMethod": {
      "type": "CreditCard",
      "cardNumber": "string",
      "expiryMonth": "int",
      "expiryYear": "int",
      "cvv": "string",
      "cardHolderName": "string"
    },
    "billingAddress": {
      "addressLine1": "string",
      "city": "string",
      "state": "string",
      "zipCode": "string",
      "country": "string"
    },
    "orderId": "string",
    "description": "string"
  },
  "response": {
    "success": true,
    "transactionId": "string",
    "status": "Success|Failed|Pending",
    "amount": "decimal",
    "currency": "USD",
    "processingFee": "decimal",
    "authorizationCode": "string",
    "timestamp": "datetime",
    "errorCode": "string",
    "errorMessage": "string"
  }
}
```

### 6.2 Email Service Integration (SendGrid)

#### SendGrid Configuration
```csharp
public class SendGridSettings
{
    public string ApiKey { get; set; }
    public string FromEmail { get; set; }
    public string FromName { get; set; }
    public Dictionary<string, string> Templates { get; set; } = new()
    {
        ["OrderConfirmation"] = "d-1234567890abcdef",
        ["OrderShipped"] = "d-abcdef1234567890",
        ["PasswordReset"] = "d-567890abcdef1234",
        ["WelcomeEmail"] = "d-cdef1234567890ab"
    };
}
```

#### Email Templates

##### Order Confirmation Template
```json
{
  "templateId": "d-1234567890abcdef",
  "dynamicTemplateData": {
    "customerName": "string",
    "orderNumber": "string",
    "orderDate": "string",
    "totalAmount": "string",
    "items": [
      {
        "title": "string",
        "author": "string",
        "quantity": "int",
        "price": "string"
      }
    ],
    "shippingAddress": {
      "fullAddress": "string"
    },
    "estimatedDelivery": "string"
  }
}
```

##### Order Shipped Template
```json
{
  "templateId": "d-abcdef1234567890",
  "dynamicTemplateData": {
    "customerName": "string",
    "orderNumber": "string",
    "trackingNumber": "string",
    "carrier": "string",
    "estimatedDelivery": "string",
    "trackingUrl": "string"
  }
}
```

### 6.3 External Service Integration Patterns

#### HTTP Client Configuration
```csharp
public class HttpClientConfiguration
{
    public static void ConfigureHttpClients(IServiceCollection services, IConfiguration configuration)
    {
        // Payment Service Client
        services.AddHttpClient<IPaymentService, PaymentService>(client =>
        {
            client.BaseAddress = new Uri(configuration["PaymentService:BaseUrl"]);
            client.Timeout = TimeSpan.FromSeconds(30);
            client.DefaultRequestHeaders.Add("X-API-Key", configuration["PaymentService:ApiKey"]);
        })
        .AddPolicyHandler(GetRetryPolicy())
        .AddPolicyHandler(GetCircuitBreakerPolicy());
        
        // Email Service Client
        services.AddHttpClient<IEmailService, EmailService>(client =>
        {
            client.BaseAddress = new Uri("https://api.sendgrid.com/");
            client.DefaultRequestHeaders.Add("Authorization", $"Bearer {configuration["SendGrid:ApiKey"]}");
        })
        .AddPolicyHandler(GetRetryPolicy());
    }
    
    private static IAsyncPolicy<HttpResponseMessage> GetRetryPolicy()
    {
        return Policy
            .HandleResult<HttpResponseMessage>(r => !r.IsSuccessStatusCode)
            .WaitAndRetryAsync(
                retryCount: 3,
                sleepDurationProvider: retryAttempt => TimeSpan.FromSeconds(Math.Pow(2, retryAttempt)),
                onRetry: (outcome, timespan, retryCount, context) =>
                {
                    Console.WriteLine($"Retry {retryCount} after {timespan} seconds");
                });
    }
    
    private static IAsyncPolicy<HttpResponseMessage> GetCircuitBreakerPolicy()
    {
        return Policy
            .HandleResult<HttpResponseMessage>(r => !r.IsSuccessStatusCode)
            .CircuitBreakerAsync(
                handledEventsAllowedBeforeBreaking: 3,
                durationOfBreak: TimeSpan.FromSeconds(30));
    }
}
```

## 7. API Versioning Strategy

### 7.1 Versioning Approach
We'll use URL path versioning for clear API evolution:

```
/api/v1/books
/api/v2/books
```

### 7.2 Version Configuration
```csharp
public class ApiVersioningConfiguration
{
    public static void ConfigureApiVersioning(IServiceCollection services)
    {
        services.AddApiVersioning(options =>
        {
            options.DefaultApiVersion = new ApiVersion(1, 0);
            options.AssumeDefaultVersionWhenUnspecified = true;
            options.ApiVersionReader = ApiVersionReader.Combine(
                new UrlSegmentApiVersionReader(),
                new