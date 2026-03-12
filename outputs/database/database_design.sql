# Online Bookstore Database Design - SQL Server

## 1. Entity-Relationship Diagram (Text-Based)

```
USERS (1) ----< USER_ADDRESSES (M)
USERS (1) ----< ORDERS (M)
USERS (1) ----< SHOPPING_CART (M)
USERS (1) ----< RETURN_REQUESTS (M)

CATEGORIES (1) ----< BOOKS (M)
PUBLISHERS (1) ----< BOOKS (M)
AUTHORS (M) ----< BOOK_AUTHORS (M) >---- BOOKS (M)

BOOKS (1) ----< ORDER_ITEMS (M)
BOOKS (1) ----< SHOPPING_CART (M)
BOOKS (1) ----< INVENTORY (1)
BOOKS (1) ----< RETURN_REQUEST_ITEMS (M)

ORDERS (1) ----< ORDER_ITEMS (M)
ORDERS (1) ----< PAYMENTS (M)
ORDERS (1) ----< SHIPMENTS (M)
ORDERS (1) ----< EMAIL_NOTIFICATIONS (M)
ORDERS (1) ----< RETURN_REQUESTS (M)

RETURN_REQUESTS (1) ----< RETURN_REQUEST_ITEMS (M)

PAYMENT_METHODS (1) ----< PAYMENTS (M)

SHIPMENT_PROVIDERS (1) ----< SHIPMENTS (M)

EMAIL_TEMPLATES (1) ----< EMAIL_NOTIFICATIONS (M)

ADMIN_USERS (1) ----< AUDIT_LOGS (M)
```

## 2. Complete DDL Scripts

```sql
-- =============================================
-- Online Bookstore Database Schema
-- SQL Server Implementation
-- Version: 1.0.0
-- =============================================

USE master;
GO

-- Create Database
IF NOT EXISTS (SELECT name FROM sys.databases WHERE name = 'OnlineBookstore')
BEGIN
    CREATE DATABASE OnlineBookstore
    ON (
        NAME = 'OnlineBookstore_Data',
        FILENAME = 'C:\Data\OnlineBookstore_Data.mdf',
        SIZE = 1GB,
        MAXSIZE = 10GB,
        FILEGROWTH = 100MB
    )
    LOG ON (
        NAME = 'OnlineBookstore_Log',
        FILENAME = 'C:\Data\OnlineBookstore_Log.ldf',
        SIZE = 100MB,
        MAXSIZE = 1GB,
        FILEGROWTH = 10MB
    );
END
GO

USE OnlineBookstore;
GO

-- Enable snapshot isolation for better concurrency
ALTER DATABASE OnlineBookstore SET ALLOW_SNAPSHOT_ISOLATION ON;
ALTER DATABASE OnlineBookstore SET READ_COMMITTED_SNAPSHOT ON;
GO

-- =============================================
-- USERS AND AUTHENTICATION
-- =============================================

CREATE TABLE Users (
    UserID UNIQUEIDENTIFIER PRIMARY KEY DEFAULT NEWID(),
    Email NVARCHAR(255) NOT NULL UNIQUE,
    PasswordHash NVARCHAR(255) NOT NULL,
    PasswordSalt NVARCHAR(255) NOT NULL,
    FirstName NVARCHAR(100) NOT NULL,
    LastName NVARCHAR(100) NOT NULL,
    PhoneNumber NVARCHAR(20) NULL,
    DateOfBirth DATE NULL,
    IsActive BIT NOT NULL DEFAULT 1,
    IsEmailVerified BIT NOT NULL DEFAULT 0,
    EmailVerificationToken NVARCHAR(255) NULL,
    PasswordResetToken NVARCHAR(255) NULL,
    PasswordResetExpiry DATETIME2 NULL,
    LastLoginDate DATETIME2 NULL,
    CreatedDate DATETIME2 NOT NULL DEFAULT GETUTCDATE(),
    ModifiedDate DATETIME2 NOT NULL DEFAULT GETUTCDATE(),
    CreatedBy UNIQUEIDENTIFIER NULL,
    ModifiedBy UNIQUEIDENTIFIER NULL
);

CREATE TABLE UserAddresses (
    AddressID UNIQUEIDENTIFIER PRIMARY KEY DEFAULT NEWID(),
    UserID UNIQUEIDENTIFIER NOT NULL,
    AddressType NVARCHAR(20) NOT NULL CHECK (AddressType IN ('Billing', 'Shipping')),
    FirstName NVARCHAR(100) NOT NULL,
    LastName NVARCHAR(100) NOT NULL,
    AddressLine1 NVARCHAR(255) NOT NULL,
    AddressLine2 NVARCHAR(255) NULL,
    City NVARCHAR(100) NOT NULL,
    StateProvince NVARCHAR(100) NOT NULL,
    PostalCode NVARCHAR(20) NOT NULL,
    Country NVARCHAR(100) NOT NULL DEFAULT 'United States',
    IsDefault BIT NOT NULL DEFAULT 0,
    IsActive BIT NOT NULL DEFAULT 1,
    CreatedDate DATETIME2 NOT NULL DEFAULT GETUTCDATE(),
    ModifiedDate DATETIME2 NOT NULL DEFAULT GETUTCDATE(),
    FOREIGN KEY (UserID) REFERENCES Users(UserID) ON DELETE CASCADE
);

CREATE TABLE AdminUsers (
    AdminUserID UNIQUEIDENTIFIER PRIMARY KEY DEFAULT NEWID(),
    Username NVARCHAR(100) NOT NULL UNIQUE,
    Email NVARCHAR(255) NOT NULL UNIQUE,
    PasswordHash NVARCHAR(255) NOT NULL,
    PasswordSalt NVARCHAR(255) NOT NULL,
    FirstName NVARCHAR(100) NOT NULL,
    LastName NVARCHAR(100) NOT NULL,
    Role NVARCHAR(50) NOT NULL CHECK (Role IN ('SuperAdmin', 'Admin', 'Manager', 'Staff')),
    IsActive BIT NOT NULL DEFAULT 1,
    LastLoginDate DATETIME2 NULL,
    CreatedDate DATETIME2 NOT NULL DEFAULT GETUTCDATE(),
    ModifiedDate DATETIME2 NOT NULL DEFAULT GETUTCDATE(),
    CreatedBy UNIQUEIDENTIFIER NULL,
    ModifiedBy UNIQUEIDENTIFIER NULL
);

-- =============================================
-- CATALOG MANAGEMENT
-- =============================================

CREATE TABLE Categories (
    CategoryID UNIQUEIDENTIFIER PRIMARY KEY DEFAULT NEWID(),
    CategoryName NVARCHAR(100) NOT NULL UNIQUE,
    Description NVARCHAR(500) NULL,
    ParentCategoryID UNIQUEIDENTIFIER NULL,
    DisplayOrder INT NOT NULL DEFAULT 0,
    IsActive BIT NOT NULL DEFAULT 1,
    CreatedDate DATETIME2 NOT NULL DEFAULT GETUTCDATE(),
    ModifiedDate DATETIME2 NOT NULL DEFAULT GETUTCDATE(),
    FOREIGN KEY (ParentCategoryID) REFERENCES Categories(CategoryID)
);

CREATE TABLE Publishers (
    PublisherID UNIQUEIDENTIFIER PRIMARY KEY DEFAULT NEWID(),
    PublisherName NVARCHAR(255) NOT NULL UNIQUE,
    ContactEmail NVARCHAR(255) NULL,
    ContactPhone NVARCHAR(20) NULL,
    Website NVARCHAR(255) NULL,
    AddressLine1 NVARCHAR(255) NULL,
    AddressLine2 NVARCHAR(255) NULL,
    City NVARCHAR(100) NULL,
    StateProvince NVARCHAR(100) NULL,
    PostalCode NVARCHAR(20) NULL,
    Country NVARCHAR(100) NULL,
    IsActive BIT NOT NULL DEFAULT 1,
    CreatedDate DATETIME2 NOT NULL DEFAULT GETUTCDATE(),
    ModifiedDate DATETIME2 NOT NULL DEFAULT GETUTCDATE()
);

CREATE TABLE Authors (
    AuthorID UNIQUEIDENTIFIER PRIMARY KEY DEFAULT NEWID(),
    FirstName NVARCHAR(100) NOT NULL,
    LastName NVARCHAR(100) NOT NULL,
    Biography NVARCHAR(MAX) NULL,
    DateOfBirth DATE NULL,
    DateOfDeath DATE NULL,
    Nationality NVARCHAR(100) NULL,
    Website NVARCHAR(255) NULL,
    IsActive BIT NOT NULL DEFAULT 1,
    CreatedDate DATETIME2 NOT NULL DEFAULT GETUTCDATE(),
    ModifiedDate DATETIME2 NOT NULL DEFAULT GETUTCDATE()
);

CREATE TABLE Books (
    BookID UNIQUEIDENTIFIER PRIMARY KEY DEFAULT NEWID(),
    ISBN13 NVARCHAR(13) NOT NULL UNIQUE,
    ISBN10 NVARCHAR(10) NULL,
    Title NVARCHAR(500) NOT NULL,
    Subtitle NVARCHAR(500) NULL,
    Description NVARCHAR(MAX) NULL,
    PublisherID UNIQUEIDENTIFIER NOT NULL,
    CategoryID UNIQUEIDENTIFIER NOT NULL,
    PublicationDate DATE NULL,
    Edition NVARCHAR(50) NULL,
    Language NVARCHAR(50) NOT NULL DEFAULT 'English',
    PageCount INT NULL,
    Format NVARCHAR(50) NOT NULL CHECK (Format IN ('Hardcover', 'Paperback', 'eBook', 'Audiobook')),
    Dimensions NVARCHAR(100) NULL,
    Weight DECIMAL(8,2) NULL,
    Price DECIMAL(10,2) NOT NULL CHECK (Price >= 0),
    CompareAtPrice DECIMAL(10,2) NULL CHECK (CompareAtPrice >= Price),
    CoverImageURL NVARCHAR(500) NULL,
    IsActive BIT NOT NULL DEFAULT 1,
    IsFeatured BIT NOT NULL DEFAULT 0,
    CreatedDate DATETIME2 NOT NULL DEFAULT GETUTCDATE(),
    ModifiedDate DATETIME2 NOT NULL DEFAULT GETUTCDATE(),
    FOREIGN KEY (PublisherID) REFERENCES Publishers(PublisherID),
    FOREIGN KEY (CategoryID) REFERENCES Categories(CategoryID)
);

CREATE TABLE BookAuthors (
    BookAuthorID UNIQUEIDENTIFIER PRIMARY KEY DEFAULT NEWID(),
    BookID UNIQUEIDENTIFIER NOT NULL,
    AuthorID UNIQUEIDENTIFIER NOT NULL,
    AuthorOrder INT NOT NULL DEFAULT 1,
    Role NVARCHAR(50) NOT NULL DEFAULT 'Author' CHECK (Role IN ('Author', 'Co-Author', 'Editor', 'Translator')),
    CreatedDate DATETIME2 NOT NULL DEFAULT GETUTCDATE(),
    FOREIGN KEY (BookID) REFERENCES Books(BookID) ON DELETE CASCADE,
    FOREIGN KEY (AuthorID) REFERENCES Authors(AuthorID),
    UNIQUE (BookID, AuthorID, Role)
);

CREATE TABLE Inventory (
    InventoryID UNIQUEIDENTIFIER PRIMARY KEY DEFAULT NEWID(),
    BookID UNIQUEIDENTIFIER NOT NULL UNIQUE,
    QuantityOnHand INT NOT NULL DEFAULT 0 CHECK (QuantityOnHand >= 0),
    QuantityReserved INT NOT NULL DEFAULT 0 CHECK (QuantityReserved >= 0),
    QuantityAvailable AS (QuantityOnHand - QuantityReserved) PERSISTED,
    ReorderLevel INT NOT NULL DEFAULT 10,
    MaxStockLevel INT NOT NULL DEFAULT 1000,
    LastRestockedDate DATETIME2 NULL,
    CreatedDate DATETIME2 NOT NULL DEFAULT GETUTCDATE(),
    ModifiedDate DATETIME2 NOT NULL DEFAULT GETUTCDATE(),
    FOREIGN KEY (BookID) REFERENCES Books(BookID) ON DELETE CASCADE
);

-- =============================================
-- SHOPPING AND ORDERS
-- =============================================

CREATE TABLE ShoppingCart (
    CartID UNIQUEIDENTIFIER PRIMARY KEY DEFAULT NEWID(),
    UserID UNIQUEIDENTIFIER NOT NULL,
    BookID UNIQUEIDENTIFIER NOT NULL,
    Quantity INT NOT NULL DEFAULT 1 CHECK (Quantity > 0),
    UnitPrice DECIMAL(10,2) NOT NULL CHECK (UnitPrice >= 0),
    CreatedDate DATETIME2 NOT NULL DEFAULT GETUTCDATE(),
    ModifiedDate DATETIME2 NOT NULL DEFAULT GETUTCDATE(),
    FOREIGN KEY (UserID) REFERENCES Users(UserID) ON DELETE CASCADE,
    FOREIGN KEY (BookID) REFERENCES Books(BookID),
    UNIQUE (UserID, BookID)
);

CREATE TABLE Orders (
    OrderID UNIQUEIDENTIFIER PRIMARY KEY DEFAULT NEWID(),
    OrderNumber AS ('ORD-' + FORMAT(YEAR(CreatedDate), '0000') + '-' + FORMAT(MONTH(CreatedDate), '00') + '-' + RIGHT('000000' + CAST(ABS(CHECKSUM(OrderID)) % 1000000 AS VARCHAR(6)), 6)) PERSISTED,
    UserID UNIQUEIDENTIFIER NOT NULL,
    OrderStatus NVARCHAR(50) NOT NULL DEFAULT 'Pending' CHECK (OrderStatus IN ('Pending', 'Processing', 'Shipped', 'Delivered', 'Cancelled', 'Refunded')),
    SubtotalAmount DECIMAL(10,2) NOT NULL CHECK (SubtotalAmount >= 0),
    TaxAmount DECIMAL(10,2) NOT NULL DEFAULT 0 CHECK (TaxAmount >= 0),
    ShippingAmount DECIMAL(10,2) NOT NULL DEFAULT 0 CHECK (ShippingAmount >= 0),
    DiscountAmount DECIMAL(10,2) NOT NULL DEFAULT 0 CHECK (DiscountAmount >= 0),
    TotalAmount DECIMAL(10,2) NOT NULL CHECK (TotalAmount >= 0),
    CurrencyCode NCHAR(3) NOT NULL DEFAULT 'USD',
    
    -- Billing Address
    BillingFirstName NVARCHAR(100) NOT NULL,
    BillingLastName NVARCHAR(100) NOT NULL,
    BillingAddressLine1 NVARCHAR(255) NOT NULL,
    BillingAddressLine2 NVARCHAR(255) NULL,
    BillingCity NVARCHAR(100) NOT NULL,
    BillingStateProvince NVARCHAR(100) NOT NULL,
    BillingPostalCode NVARCHAR(20) NOT NULL,
    BillingCountry NVARCHAR(100) NOT NULL,
    
    -- Shipping Address
    ShippingFirstName NVARCHAR(100) NOT NULL,
    ShippingLastName NVARCHAR(100) NOT NULL,
    ShippingAddressLine1 NVARCHAR(255) NOT NULL,
    ShippingAddressLine2 NVARCHAR(255) NULL,
    ShippingCity NVARCHAR(100) NOT NULL,
    ShippingStateProvince NVARCHAR(100) NOT NULL,
    ShippingPostalCode NVARCHAR(20) NOT NULL,
    ShippingCountry NVARCHAR(100) NOT NULL,
    
    Notes NVARCHAR(1000) NULL,
    CreatedDate DATETIME2 NOT NULL DEFAULT GETUTCDATE(),
    ModifiedDate DATETIME2 NOT NULL DEFAULT GETUTCDATE(),
    FOREIGN KEY (UserID) REFERENCES Users(UserID)
);

CREATE TABLE OrderItems (
    OrderItemID UNIQUEIDENTIFIER PRIMARY KEY DEFAULT NEWID(),
    OrderID UNIQUEIDENTIFIER NOT NULL,
    BookID UNIQUEIDENTIFIER NOT NULL,
    Quantity INT NOT NULL CHECK (Quantity > 0),
    UnitPrice DECIMAL(10,2) NOT NULL CHECK (UnitPrice >= 0),
    TotalPrice AS (Quantity * UnitPrice) PERSISTED,
    CreatedDate DATETIME2 NOT NULL DEFAULT GETUTCDATE(),
    FOREIGN KEY (OrderID) REFERENCES Orders(OrderID) ON DELETE CASCADE,
    FOREIGN KEY (BookID) REFERENCES Books(BookID)
);

-- =============================================
-- PAYMENT PROCESSING
-- =============================================

CREATE TABLE PaymentMethods (
    PaymentMethodID UNIQUEIDENTIFIER PRIMARY KEY DEFAULT NEWID(),
    MethodName NVARCHAR(50) NOT NULL UNIQUE,
    IsActive BIT NOT NULL DEFAULT 1,
    CreatedDate DATETIME2 NOT NULL DEFAULT GETUTCDATE()
);

CREATE TABLE Payments (
    PaymentID UNIQUEIDENTIFIER PRIMARY KEY DEFAULT NEWID(),
    OrderID UNIQUEIDENTIFIER NOT NULL,
    PaymentMethodID UNIQUEIDENTIFIER NOT NULL,
    PaymentStatus NVARCHAR(50) NOT NULL DEFAULT 'Pending' CHECK (PaymentStatus IN ('Pending', 'Processing', 'Completed', 'Failed', 'Cancelled', 'Refunded')),
    Amount DECIMAL(10,2) NOT NULL CHECK (Amount > 0),
    CurrencyCode NCHAR(3) NOT NULL DEFAULT 'USD',
    
    -- Mock Credit Card Information (encrypted in production)
    CardHolderName NVARCHAR(255) NULL,
    CardNumberMasked NVARCHAR(20) NULL, -- Only last 4 digits stored
    CardType NVARCHAR(20) NULL,
    ExpiryMonth INT NULL CHECK (ExpiryMonth BETWEEN 1 AND 12),
    ExpiryYear INT NULL CHECK (ExpiryYear >= YEAR(GETDATE())),
    
    TransactionID NVARCHAR(255) NULL,
    GatewayResponse NVARCHAR(MAX) NULL,
    ProcessedDate DATETIME2 NULL,
    CreatedDate DATETIME2 NOT NULL DEFAULT GETUTCDATE(),
    ModifiedDate DATETIME2 NOT NULL DEFAULT GETUTCDATE(),
    FOREIGN KEY (OrderID) REFERENCES Orders(OrderID),
    FOREIGN KEY (PaymentMethodID) REFERENCES PaymentMethods(PaymentMethodID)
);

-- =============================================
-- SHIPPING AND FULFILLMENT
-- =============================================

CREATE TABLE ShipmentProviders (
    ProviderID UNIQUEIDENTIFIER PRIMARY KEY DEFAULT NEWID(),
    ProviderName NVARCHAR(100) NOT NULL UNIQUE,
    ContactEmail NVARCHAR(255) NULL,
    ContactPhone NVARCHAR(20) NULL,
    Website NVARCHAR(255) NULL,
    IsActive BIT NOT NULL DEFAULT 1,
    CreatedDate DATETIME2 NOT NULL DEFAULT GETUTCDATE()
);

CREATE TABLE Shipments (
    ShipmentID UNIQUEIDENTIFIER PRIMARY KEY DEFAULT NEWID(),
    OrderID UNIQUEIDENTIFIER NOT NULL,
    ProviderID UNIQUEIDENTIFIER NOT NULL,
    TrackingNumber NVARCHAR(100) NULL,
    ShipmentStatus NVARCHAR(50) NOT NULL DEFAULT 'Preparing' CHECK (ShipmentStatus IN ('Preparing', 'Shipped', 'InTransit', 'Delivered', 'Exception', 'Returned')),
    ShippedDate DATETIME2 NULL,
    EstimatedDeliveryDate DATETIME2 NULL,
    ActualDeliveryDate DATETIME2 NULL,
    ShippingCost DECIMAL(10,2) NOT NULL DEFAULT 0,
    Weight DECIMAL(8,2) NULL,
    Dimensions NVARCHAR(100) NULL,
    Notes NVARCHAR(1000) NULL,
    CreatedDate DATETIME2 NOT NULL DEFAULT GETUTCDATE(),
    ModifiedDate DATETIME2 NOT NULL DEFAULT GETUTCDATE(),
    FOREIGN KEY (OrderID) REFERENCES Orders(OrderID),
    FOREIGN KEY (ProviderID) REFERENCES ShipmentProviders(ProviderID)
);

-- =============================================
-- RETURNS AND REFUNDS
-- =============================================

CREATE TABLE ReturnRequests (
    ReturnRequestID UNIQUEIDENTIFIER PRIMARY KEY DEFAULT NEWID(),
    ReturnNumber AS ('RET-' + FORMAT(YEAR(CreatedDate), '0000') + '-' + FORMAT(MONTH(CreatedDate), '00') + '-' + RIGHT('000000' + CAST(ABS(CHECKSUM(ReturnRequestID)) % 1000000 AS VARCHAR(6)), 6)) PERSISTED,
    OrderID UNIQUEIDENTIFIER NOT NULL,
    UserID UNIQUEIDENTIFIER NOT NULL,
    ReturnReason NVARCHAR(100) NOT NULL CHECK (ReturnReason IN ('Defective', 'Wrong Item', 'Not as Described', 'Changed Mind', 'Damaged in Shipping', 'Other')),
    ReturnStatus NVARCHAR(50) NOT NULL DEFAULT 'Requested' CHECK (ReturnStatus IN ('Requested', 'Approved', 'Rejected', 'Received', 'Processed', 'Refunded')),
    Description NVARCHAR(1000) NULL,
    RefundAmount DECIMAL(10,2) NULL CHECK (RefundAmount >= 0),
    ProcessedDate DATETIME2 NULL,
    CreatedDate DATETIME2 NOT NULL DEFAULT GETUTCDATE(),
    ModifiedDate DATETIME2 NOT NULL DEFAULT GETUTCDATE(),
    FOREIGN KEY (OrderID) REFERENCES Orders(OrderID),
    FOREIGN KEY (UserID) REFERENCES Users(UserID)
);

CREATE TABLE ReturnRequestItems (
    ReturnRequestItemID UNIQUEIDENTIFIER PRIMARY KEY DEFAULT NEWID(),
    ReturnRequestID UNIQUEIDENTIFIER NOT NULL,
    BookID UNIQUEIDENTIFIER NOT NULL,
    Quantity INT NOT NULL CHECK (Quantity > 0),
    UnitPrice DECIMAL(10,2) NOT NULL CHECK (UnitPrice >= 0),
    RefundAmount AS (Quantity * UnitPrice) PERSISTED,
    Condition NVARCHAR(50) NULL CHECK (Condition IN ('New', 'Like New', 'Good', 'Fair', 'Poor', 'Damaged')),
    CreatedDate DATETIME2 NOT NULL DEFAULT GETUTCDATE(),
    FOREIGN KEY (ReturnRequestID) REFERENCES ReturnRequests(ReturnRequestID) ON DELETE CASCADE,
    FOREIGN KEY (BookID) REFERENCES Books(BookID)
);

-- =============================================
-- NOTIFICATIONS
-- =============================================

CREATE TABLE EmailTemplates (
    TemplateID UNIQUEIDENTIFIER PRIMARY KEY DEFAULT NEWID(),
    TemplateName NVARCHAR(100) NOT NULL UNIQUE,
    Subject NVARCHAR(255) NOT NULL,
    BodyHtml NVARCHAR(MAX) NOT NULL,
    BodyText NVARCHAR(MAX) NULL,
    IsActive BIT NOT NULL DEFAULT 1,
    CreatedDate DATETIME2 NOT NULL DEFAULT GETUTCDATE(),
    ModifiedDate DATETIME2 NOT NULL DEFAULT GETUTCDATE()
);

CREATE TABLE EmailNotifications (
    NotificationID UNIQUEIDENTIFIER PRIMARY KEY DEFAULT NEWID(),
    OrderID UNIQUEIDENTIFIER NULL,
    UserID UNIQUEIDENTIFIER NOT NULL,
    TemplateID UNIQUEIDENTIFIER NOT NULL,
    ToEmail NVARCHAR(255) NOT NULL,
    Subject NVARCHAR(255) NOT NULL,
    BodyHtml NVARCHAR(MAX) NOT NULL,
    BodyText NVARCHAR(MAX) NULL,
    Status NVARCHAR(50) NOT NULL DEFAULT 'Pending' CHECK (Status IN ('Pending', 'Sent', 'Failed', 'Cancelled')),
    SentDate DATETIME2 NULL,
    ErrorMessage NVARCHAR(1000) NULL,
    RetryCount INT NOT NULL DEFAULT 0,
    CreatedDate DATETIME2 NOT NULL DEFAULT GETUTCDATE(),
    FOREIGN KEY (OrderID) REFERENCES Orders(OrderID),
    FOREIGN KEY (UserID) REFERENCES Users(UserID),
    FOREIGN KEY (TemplateID) REFERENCES EmailTemplates(TemplateID)
);

-- =============================================
-- AUDIT AND LOGGING
-- =============================================

CREATE TABLE AuditLogs (
    AuditLogID UNIQUEIDENTIFIER PRIMARY KEY DEFAULT NEWID(),
    TableName NVARCHAR(128) NOT NULL,
    RecordID UNIQUEIDENTIFIER NOT NULL,
    Action NVARCHAR(10) NOT NULL CHECK (Action IN ('INSERT', 'UPDATE', 'DELETE')),
    OldValues NVARCHAR(MAX) NULL,
    NewValues NVARCHAR(MAX) NULL,
    ChangedBy UNIQUEIDENTIFIER NULL,
    ChangedDate DATETIME2 NOT NULL DEFAULT GETUTCDATE(),
    FOREIGN KEY (ChangedBy) REFERENCES AdminUsers(AdminUserID)
);
```

## 3. Foreign Key Relationships

```sql
-- =============================================
-- FOREIGN KEY RELATIONSHIPS SUMMARY
-- =============================================

-- User Management
ALTER TABLE UserAddresses ADD CONSTRAINT FK_UserAddresses_Users 
    FOREIGN KEY (UserID) REFERENCES Users(UserID) ON DELETE CASCADE;

-- Catalog Management
ALTER TABLE Categories ADD CONSTRAINT FK_Categories_ParentCategory 
    FOREIGN KEY (ParentCategoryID) REFERENCES Categories(CategoryID);

ALTER TABLE Books ADD CONSTRAINT FK_Books_Publishers 
    FOREIGN KEY (PublisherID) REFERENCES Publishers(PublisherID);

ALTER TABLE Books ADD CONSTRAINT FK_Books_Categories 
    FOREIGN KEY (CategoryID) REFERENCES Categories(CategoryID);

ALTER TABLE BookAuthors ADD CONSTRAINT FK_BookAuthors_Books 
    FOREIGN KEY (BookID) REFERENCES Books(BookID) ON DELETE CASCADE;

ALTER TABLE BookAuthors ADD CONSTRAINT FK_BookAuthors_Authors 
    FOREIGN KEY (AuthorID) REFERENCES Authors(AuthorID);

ALTER TABLE Inventory ADD CONSTRAINT FK_Inventory_Books 
    FOREIGN KEY (BookID) REFERENCES Books(BookID) ON DELETE CASCADE;

-- Shopping and Orders
ALTER TABLE ShoppingCart ADD CONSTRAINT FK_ShoppingCart_Users 
    FOREIGN KEY (UserID) REFERENCES Users(UserID) ON DELETE CASCADE;

ALTER TABLE ShoppingCart ADD CONSTRAINT FK_ShoppingCart_Books 
    FOREIGN KEY (BookID) REFERENCES Books(BookID);

ALTER TABLE Orders ADD CONSTRAINT FK_Orders_Users 
    FOREIGN KEY (UserID) REFERENCES Users(UserID);

ALTER TABLE OrderItems ADD CONSTRAINT FK_OrderItems_Orders 
    FOREIGN KEY (OrderID) REFERENCES Orders(OrderID) ON DELETE CASCADE;

ALTER TABLE OrderItems ADD CONSTRAINT FK_OrderItems_Books 
    FOREIGN KEY (BookID) REFERENCES Books(BookID);

-- Payment Processing
ALTER TABLE Payments ADD CONSTRAINT FK_Payments_Orders 
    FOREIGN KEY (OrderID) REFERENCES Orders(OrderID);

ALTER TABLE Payments ADD CONSTRAINT FK_Payments_PaymentMethods 
    FOREIGN KEY (PaymentMethodID) REFERENCES PaymentMethods(PaymentMethodID);

-- Shipping
ALTER TABLE Shipments ADD CONSTRAINT FK_Shipments_Orders 
    FOREIGN KEY (OrderID) REFERENCES Orders(OrderID);

ALTER TABLE Shipments ADD CONSTRAINT FK_Shipments_Providers 
    FOREIGN KEY (ProviderID) REFERENCES ShipmentProviders(ProviderID);

-- Returns
ALTER TABLE ReturnRequests ADD CONSTRAINT FK_ReturnRequests_Orders 
    FOREIGN KEY (OrderID) REFERENCES Orders(OrderID);

ALTER TABLE ReturnRequests ADD CONSTRAINT FK_ReturnRequests_Users 
    FOREIGN KEY (UserID) REFERENCES Users(UserID);

ALTER TABLE ReturnRequestItems ADD CONSTRAINT FK_ReturnRequestItems_ReturnRequests 
    FOREIGN KEY (ReturnRequestID) REFERENCES ReturnRequests(ReturnRequestID) ON DELETE CASCADE;

ALTER TABLE ReturnRequestItems ADD CONSTRAINT FK_ReturnRequestItems_Books 
    FOREIGN KEY (BookID) REFERENCES Books(BookID);

-- Notifications
ALTER TABLE EmailNotifications ADD CONSTRAINT FK_EmailNotifications_Orders 
    FOREIGN KEY (OrderID) REFERENCES Orders(OrderID);

ALTER TABLE EmailNotifications ADD CONSTRAINT FK_EmailNotifications_Users 
    FOREIGN KEY (UserID) REFERENCES Users(UserID);

ALTER TABLE EmailNotifications ADD CONSTRAINT FK_EmailNotifications_Templates 
    FOREIGN KEY (TemplateID) REFERENCES EmailTemplates(TemplateID);

-- Audit
ALTER TABLE AuditLogs ADD CONSTRAINT FK_AuditLogs_AdminUsers 
    FOREIGN KEY (ChangedBy) REFERENCES AdminUsers(AdminUserID);
```

## 4. Indexes Strategy

```sql
-- =============================================
-- COMPREHENSIVE INDEXING STRATEGY
-- =============================================

-- Users Table Indexes
CREATE NONCLUSTERED INDEX IX_Users_Email ON Users(Email);
CREATE NONCLUSTERED INDEX IX_Users_IsActive ON Users(IsActive) WHERE IsActive = 1;
CREATE NONCLUSTERED INDEX IX_Users_CreatedDate ON Users(CreatedDate);
CREATE NONCLUSTERED INDEX IX_Users_LastLoginDate ON Users(LastLoginDate) WHERE LastLoginDate IS NOT NULL;

-- UserAddresses Indexes
CREATE NONCLUSTERED INDEX IX_UserAddresses_UserID ON UserAddresses(UserID);
CREATE NONCLUSTERED INDEX IX_UserAddresses_UserID_Type ON UserAddresses(UserID, AddressType) WHERE IsActive = 1;

-- Books Table Indexes (Critical for search performance)
CREATE NONCLUSTERED INDEX IX_Books_ISBN13 ON Books(ISBN13);
CREATE NONCLUSTERED INDEX IX_Books_ISBN10 ON Books(ISBN10) WHERE ISBN10 IS NOT NULL;
CREATE NONCLUSTERED INDEX IX_Books_Title ON Books(Title);
CREATE NONCLUSTERED INDEX IX_Books_PublisherID ON Books(PublisherID);
CREATE NONCLUSTERED INDEX IX_Books_CategoryID ON Books(CategoryID);
CREATE NONCLUSTERED INDEX IX_Books_IsActive ON Books(IsActive) WHERE IsActive = 1;
CREATE NONCLUSTERED INDEX IX_Books_IsFeatured ON Books(IsFeatured) WHERE IsFeatured = 1;
CREATE NONCLUSTERED INDEX IX_Books_Price ON Books(Price);

-- Full-text search indexes for advanced book search
CREATE FULLTEXT CATALOG BookSearchCatalog AS DEFAULT;
CREATE FULLTEXT INDEX ON Books(Title, Description) KEY INDEX PK__Books__3DE0C2077F60ED59;

-- Authors and BookAuthors Indexes
CREATE NONCLUSTERED INDEX IX_Authors_LastName_FirstName ON Authors(LastName, FirstName);
CREATE NONCLUSTERED INDEX IX_BookAuthors_BookID ON BookAuthors(BookID);
CREATE NONCLUSTERED INDEX IX_BookAuthors_AuthorID ON BookAuthors(AuthorID);
CREATE NONCLUSTERED INDEX IX_BookAuthors_BookID_AuthorOrder ON BookAuthors(BookID, AuthorOrder);

-- Publishers Index
CREATE NONCLUSTERED INDEX IX_Publishers_Name ON Publishers(PublisherName);

-- Categories Index
CREATE NONCLUSTERED INDEX IX_Categories_ParentID ON Categories(ParentCategoryID);
CREATE NONCLUSTERED INDEX IX_Categories_DisplayOrder ON Categories(DisplayOrder);

-- Inventory Indexes
CREATE NONCLUSTERED INDEX IX_Inventory_BookID ON Inventory(BookID);
CREATE NONCLUSTERED INDEX IX_Inventory_QuantityAvailable ON Inventory(QuantityAvailable) WHERE QuantityAvailable <= 10;

-- Shopping Cart Indexes
CREATE NONCLUSTERED INDEX IX_ShoppingCart_UserID ON ShoppingCart(UserID);
CREATE NONCLUSTERED INDEX IX_ShoppingCart_BookID ON ShoppingCart(BookID);
CREATE NONCLUSTERED INDEX IX_ShoppingCart_CreatedDate ON ShoppingCart(CreatedDate);

-- Orders Indexes (Critical for order management)
CREATE NONCLUSTERED INDEX IX_Orders_UserID ON Orders(UserID);
CREATE NONCLUSTERED INDEX IX_Orders_OrderStatus ON Orders(OrderStatus);
CREATE NONCLUSTERED INDEX IX_Orders_CreatedDate ON Orders(CreatedDate);
CREATE NONCLUSTERED INDEX IX_Orders_UserID_CreatedDate ON Orders(UserID, CreatedDate DESC);
CREATE NONCLUSTERED INDEX IX_Orders_OrderStatus_CreatedDate ON Orders(OrderStatus, CreatedDate);

-- OrderItems Indexes
CREATE NONCLUSTERED INDEX IX_OrderItems_OrderID ON OrderItems(OrderID);
CREATE NONCLUSTERED INDEX IX_OrderItems_BookID ON OrderItems(BookID);

-- Payments Indexes
CREATE NONCLUSTERED INDEX IX_Payments_OrderID ON Payments(OrderID);
CREATE NONCLUSTERED INDEX IX_Payments_PaymentStatus ON Payments(PaymentStatus);
CREATE NONCLUSTERED INDEX IX_Payments_CreatedDate ON Payments(CreatedDate);

-- Shipments Indexes
CREATE NONCLUSTERED INDEX IX_Shipments_OrderID ON Shipments(OrderID);
CREATE NONCLUSTERED INDEX IX_Shipments_TrackingNumber ON Shipments(TrackingNumber) WHERE TrackingNumber IS NOT NULL;
CREATE NONCLUSTERED INDEX IX_Shipments_ShipmentStatus ON Shipments(ShipmentStatus);

-- Return Requests Indexes
CREATE NONCLUSTERED INDEX IX_ReturnRequests_OrderID ON ReturnRequests(OrderID);
CREATE NONCLUSTERED INDEX IX_ReturnRequests_UserID ON ReturnRequests(UserID);
CREATE NONCLUSTERED INDEX IX_ReturnRequests_ReturnStatus ON ReturnRequests(ReturnStatus);

-- Email Notifications Indexes
CREATE NONCLUSTERED INDEX IX_EmailNotifications_UserID ON EmailNotifications(UserID);
CREATE NONCLUSTERED INDEX IX_EmailNotifications_Status ON EmailNotifications(Status) WHERE Status IN ('Pending', 'Failed');
CREATE NONCLUSTERED INDEX IX_EmailNotifications_CreatedDate ON EmailNotifications(CreatedDate);

-- Audit Logs Indexes
CREATE NONCLUSTERED INDEX IX_AuditLogs_TableName_RecordID ON AuditLogs(TableName, RecordID);
CREATE NONCLUSTERED INDEX IX_AuditLogs_ChangedDate ON Audit