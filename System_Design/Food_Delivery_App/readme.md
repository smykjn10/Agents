


Functional Requirement



#### Customer
* **Login**: Access personal user account.
* **View nearby restaurants**: See local dining options based on location.
* **Search restaurants**: Find specific eateries by name or cuisine.
* **Search food items**: Look up specific dishes or categories.
* **View menu**: Browse available food and drink items from a restaurant.
* **Add items to cart**: Select and store food choices before checkout.
* **Place order**: Confirm selected items and submit the request.
* **Online payment / COD**: Select a payment method and process the transaction.
* **Cancel order**: Revoke a placed order within allowed time limits.
* **View order status**: Check the current stage of the active order.
* **Track delivery partner**: View the real-time location of the rider.
* **Rate restaurant**: Provide feedback on the dining establishment.
* **Rate food**: Review the quality of the ordered dishes.
* **Rate rider**: Grade the performance of the delivery person.

#### Restaurant
* **Receive order**: Get notified of a new customer request.
* **Accept order**: Confirm capability to prepare the incoming order.
* **Reject order**: Turn down an order due to shortages or capacity limits.
* **Update preparation status**: Inform the system when food is cooking or ready.

#### Delivery Partner
* **Receive assignment**: Get notified of a pending delivery route.
* **Accept assignment**: Agree to deliver the specific order.
* **Reject assignment**: Decline the delivery request.
* **Pick up order**: Collect the prepared food from the restaurant.
* **Update delivery status**: Log milestones like "arrived at customer location."
* **Collect COD payment**: Receive cash from the user upon physical delivery.



I would include order cancellation as a functional requirement. However I would not all users to modify an order after 
it has been placed. 



I would provide live location tracking only after the delivery partner picks up the order. Until then, the user would see 
order status updates such as 'Accepted', 'Preparing', and 'Ready for Pickup'.




None Functional Requirement

The consistency and availability requirements depend on the specific feature. However, the overall system should prioritize 
high availability while minimizing compromises on consistency

For example, users should almost always be able to log in and access the home page


Feedback --> You haven't yet translated that into concrete product requirements.

# Question 1
A user presses "Place Order".

The payment succeeds.

But due to a temporary distributed system issue, the restaurant never receives the order.

As the system designer:

Would you prioritize consistency or availability for the "Place Order" workflow, and why?

# Answer 
I would prioritize consistency for the order placement workflow because placing an order is a transactional operation. 
Once payment is successful, all parties involved—the user, restaurant, and delivery partner—should have a consistent view of the order (while still trying to maximize availability). 
Losing or duplicating an order would be unacceptable from a business perspective.
    # Tier 1 / 2 level
    For the order placement workflow, I would prioritize consistency over availability because this is a transactional operation involving multiple business-critical entities such as payment, order creation, restaurant fulfillment, and delivery assignment.

    My primary concern is ensuring that once a customer receives an order confirmation, the order is reliably persisted and visible to all downstream systems.
    
    A lost order is significantly more harmful than a temporary delay in order placement because it directly impacts revenue, customer trust, and operational correctness.
    
    Therefore, I would design the system to provide strong guarantees around order creation while still striving for high availability wherever possible
    
    The cost of serving stale data is acceptable, but the cost of losing or corrupting data is not

    Order Placement
    Payment Processing
    Bank Transfer
    Ticket Booking
    Inventory Reservation
# prompt
Your answer review
Tier-1/Tier-2 interview-quality answer
Reusable phrases (universal templates)
Why the interviewer likes that answer
Notes-worthy version


# consistency vs availability
Before deciding between consistency and availability, I would evaluate the business impact of stale data versus the impact of lost or incorrect data.

If incorrect data can cause financial loss, data corruption, or business inconsistencies, I would lean towards consistency.

If the feature is primarily read-heavy and can tolerate slightly stale information, I would prioritize availability


# Schema Design

I would classify entities into actors, transactional entities and supporting entities because it helps organise the domain model.


I usually start by identifying the primary actors and the core business transaction because the business transaction often becomes the center of the domain model.

# Domain Modeling Mental Framework
Domain Modeling Framework
Actors

Who interacts with the system?

Examples:

User
Driver
Restaurant
Transactional Entities

What business event changes system state?

Examples:

Order
Ride
Payment
Booking

Characteristics:

Has lifecycle
Changes state
Generates revenue
Requires consistency
Catalog Entities

What is being browsed/searched?

Examples:

Product
Menu Item
Movie
Supporting Entities

Additional information supporting workflows.

Examples:

Address
Review
Rating
Notification


Before jumping into schema design, I'd like to identify the core domain entities and service boundaries because
the schema should naturally emerge from the business model


Before designing the schema, I'd like to quickly identify the core business entities and their relationships 
so that the schema accurately reflects the domain model -- I want to identify entities and relationships.

Before defining the APIs, I'd like to understand the key user workflows.

I generally start by identifying independent business capabilities because each capability is a potential service boundary (Scaling characteristics, Data Ownership,
Failure isolation) 
    -->  I would decompose the platform based on business capabilities and ownership boundaries
    --> Core services would be 
            user service
            restaurant service
            search service
            cart service
            order service 
            payment service 
            delivery service 
            notification service 
            review service

Features that scale differently or evolve independently are good candidates for separate services

service = A bounded business capability that owns its data and exposes APIs to perform operations on that data.

# Order Service Responsibility & Ownership

The Order Service owns the order lifecycle and acts as the source of truth for order-related information.

It is responsible for creating orders, managing state transitions, handling cancellations, and serving order history.

While it references users, restaurants, and delivery partners, the ownership of those entities remains with their respective services.

sometimes services have snapshots as well along with references  

# Question 2
# Answer 2
I would model the happy path as:

Created → Preparing → Picked Up → Out for Delivery → Delivered.

Terminal states:

Delivered, 
Cancelled
Rejected 

Failure States:
Payment Failed
Delivery Failed


Additionally, I would introduce terminal states such as Cancelled and Rejected.

Cancellation rules would depend on the current order state.
For example, cancellation may be allowed freely before food preparation starts, while later stages may require 
penalties or may not permit cancellation at all

I would allow cancellation even after pickup. However, this introduces additional considerations around refunds, 
restaurant compensation, and delivery partner compensation, which would need to be addressed through business policies



For every step in the workflow, I'd like to identify the possible failure scenarios and define how the system recovers from them.

# separation of concerns [Search service]
I would separate the Search Service because it represents a distinct business capability focused on discovery.

Additionally, search typically has very different scaling characteristics, query patterns, and storage requirements 

compared to user management. For example, search may require full-text indexing, autocomplete, ranking, and geo-based queries.


Separating it also allows the search stack and ranking algorithms to evolve independently without impacting the User Service

universal phrase :- The service has different access patterns, storage requirements, and scaling characteristics, 
which makes it a good candidate for an independent service.


# separation of concerns [Cart service]
I would separate Cart Service from Order Service because they represent different stages of the customer journey.
The Cart Service manages a mutable shopping session where users can add, remove, or modify items freely. 
In contrast, the Order Service manages a confirmed transaction with stricter consistency requirements and a well-defined fulfillment lifecycle
Keeping them separate allows each service to evolve independently and keeps the transactional order workflow isolated from frequent cart modifications.

universal phrase :- 
These entities have fundamentally different lifecycles and consistency requirements, which makes them good candidates for separate services.

This works for:

Cart vs Order
Draft vs Published Content
Session vs Transaction
Wishlist vs Order
Ride Request vs Ride

# Interview Insight 


You are starting to encounter a pattern:

Search Service

Best justification:

Different query patterns
Different scaling
Different storage
Cart Service

Best justification:

Different lifecycle
Different consistency requirements
Payment Service

Best justification:

External integrations
Security
Failure isolation
Notification Service

Best justification:

Asynchronous workload
Failure isolation

# Question 
Which service should orchestrate the workflow?
# Answer
I would make the Order Service the orchestrator because it owns the order lifecycle and acts as the source of truth for the workflow.

Payment processing, restaurant acceptance, delivery assignment, and notifications are all activities that exist to progress an order from creation to completion.

Since the Order Service owns the state machine, it is best positioned to coordinate interactions with other services while maintaining a consistent view of the order state.



# 
The user initiates the order placement workflow. After successful payment, the restaurant is notified and can either accept or reject the order.
Upon acceptance, the system searches for available delivery partners nearby and assigns the order. Once a delivery partner accepts the assignment, 
the order progresses through the fulfillment lifecycle until delivery

user 
↓
places order 
↓ 
payment done -> if payment fail --> update status as payment failed 
↓ 
restaurant confirms -> if rejected order placement status updates "Rejected" and refund the amount as per business rules 
↓ 
search for delivery partners nearby restaurant 
↓ 
request partners for delivery 
↓ 
partner accepts or rejects , if rejects search for another partner 
↓ 
food items, restaurant, price, delivery partner updates

# Synchronous vs Asynchronous
I would use synchronous communication when the outcome of one service directly determines the next step in the workflow.

For example, the Order Service may synchronously interact with the Payment Service because payment success or failure determines whether the order can proceed.

For downstream workflows such as notifications, analytics, and recommendation updates, I would use asynchronous communication 
because these services do not affect the correctness of the order lifecycle and can tolerate eventual consistency


Universal Phrase -- 
I prefer synchronous communication when an immediate business decision depends on the response, 
and asynchronous communication when the workflow can tolerate eventual consistency.



I don't think the customer should wait for restaurant acceptance. Once the order is successfully created, the user can
see the status as 'Placed'. Restaurant acceptance or rejection can happen asynchronously, and the order status can be updated as the workflow progresses.


The user-facing workflow should complete as soon as the critical business operation succeeds. Long-running downstream processes can continue asynchronously


I would make the operation idempotent by associating a unique identifier or idempotency key with the request. 
Before processing, the service would check whether the operation has already been completed.
This ensures that duplicate processing does not create inconsistent state and produces the same result even if the request is retried.


Category 1
Message Lost?
Message Delayed?
Consumer Down?

Think:

Retry
DLQ
Idempotency
Eventual Consistency

Category 2
Service A Success
Service B Failed

Think:

Distributed Transactions
Saga Pattern
Compensation
State Machines


Category 3
Concurrent Updates

Think:

Locks
Optimistic Concurrency
Versioning

Category 4
Duplicate Requests

Think:

Idempotency Keys
Deduplication


The industry moved from session-based authentication toward token-based authentication primarily to reduce shared state and improve horizontal scalability


# Question
Q1: Why is Session-Based Authentication Stateful?
Ans: Session-based authentication is considered stateful because the server maintains session information between requests.
When a request arrives, the server must retrieve the user's session state from memory, Redis, or a database to authenticate the request.

Q2: What problem occurs when sessions are stored in local memory and multiple application servers exist?
Ans: The issue is that session data is local to the server that created it. If subsequent requests are routed to a different server, 
that server will not be able to find the session and the user may appear unauthenticated.
One solution is sticky sessions, but that reduces fault tolerance because a server failure invalidates all sessions hosted on that node.
A more common production solution is a shared session store such as Redis, allowing all application servers to access the same session data.
The trade-off is an additional network hop and dependency on Redis availability.

Q. Why is Redis a concern in session-based authentication?
Ans: Redis itself is highly performant, so throughput is usually not the primary issue. The concern is that authentication 
becomes dependent on a centralized shared component. Every authenticated request requires a Redis lookup, 
which introduces network latency and operational dependency. If Redis becomes unavailable, authentication may fail across the entire platform

Q. Why is invalidating a JWT harder than invalidating a session?
Ans: Invalidating a JWT is harder because JWT authentication is stateless. The server does not maintain a centralized record of issued tokens. 
With session-based authentication, the server can simply delete the session from its store. 
With JWTs, a token remains valid as long as its signature and expiration are valid, so additional revocation mechanisms are required to invalidate it before expiry

JWT removes server-side session state, but features such as logout, token revocation, and device management often reintroduce 
state through mechanisms like blacklists or token stores.


Q. A user's laptop is stolen. What would you do?
Ans: I would immediately revoke the refresh token associated with that device so that no new access tokens can be issued.
Existing access tokens may remain valid until their short expiration period ends, which limits the attack window.
This approach balances security with the stateless nature of JWT-based authentication.


Q. Why did the industry move from sessions to JWT?
Ans:The main challenge with session-based authentication is the need for shared session state across multiple application servers. This introduces operational dependencies on components such as Redis.

To reduce shared state and improve horizontal scalability, I would use JWT-based authentication. JWT allows each server instance to validate requests independently without requiring a centralized session store.

The primary advantage is improved scalability and reduced infrastructure dependency.

The trade-off is that logout and token revocation become more complex because the server no longer maintains session state.



A bottleneck can also mean:

A component through which all traffic must pass


Redis can be used for -->
1. Cache ✅
2. Session Store ✅
3. Rate Limiting ✅
4. Distributed Locking ✅
5. Pub/Sub ✅
6. Leaderboards ✅

The Deeper Engineering Insight

This is one of the most important lessons in distributed systems.

Many technologies don't eliminate trade-offs. They merely move them.

Short-lived Access Token
+
Long-lived Refresh Token


Part 1: Access Token Theft
If an attacker steals an access token, they can impersonate the user only until the token expires. 
Since access tokens are typically short-lived (e.g., 15 minutes), the attack window is limited

If an attacker steals an access token, the impact is limited by the token's short expiration time. 
However, if an attacker steals a refresh token, they may be able to continuously obtain new access tokens until the refresh token expires or is revoked.
That's why refresh tokens are treated as highly sensitive credentials and are often stored securely and managed through revocation mechanisms


The risk is not the token itself; the risk is the duration for which an attacker can continue impersonating the user.


Login
  |
  V
Server
  |
  +----> Access Token (15 min)
  |
  +----> Refresh Token (30 days)

User Uses APIs
      |
      V
Access Token Expires
      |
      V
Send Refresh Token
      |
      V
Server Verifies
      |
      V
New Access Token


| Metric                   | Target           |
| ------------------------ | ---------------- |
| DSA Questions Solved     | 35–50/week       |
| System Designs Completed | 2/week           |
| Mock Interviews          | 2/week           |
| Articulation Sessions    | 7/week           |
| Applications Sent        | 50+/week         |
| Recruiter Conversations  | Track separately |
| Revision Sessions        | Daily            |

Problem Reasioning
solution what and how 
trade-offs



Business Goal
    ↓
Current Problem
    ↓
Reasoning
    ↓
Architecture
    ↓
Components
    ↓
Failure Handling
    ↓
Edge Cases
    ↓
Scaling
    ↓
Summary     