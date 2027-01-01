# Design patterns

This folder contains small Python examples of the classic GoF design patterns,
organized into behavioral, creational, and structural groups. Each pattern has
an implementation file and usually a matching `*_test.py` demo. The demos are
standalone examples rather than a reusable package.

The examples also retain original spelling variants in paths and class names,
including `chiain_of_responsibility`, `momento`, and `buikder`. Use the existing
directory and class names when running examples.

## Behavioral patterns

Behavioral patterns define how objects communicate, distribute work, or
change behavior over time.

### Chain of Responsibility

`behavioral/chiain_of_responsibility/` passes an expense report through a
chain of manager, director, and executive approvers. Each approver handles an
amount within its limit or forwards the report to the next approver.

### Command

`behavioral/command/` wraps a shopping-cart action in a command object. A
manager invokes commands and keeps a history so commands can be undone.

### Interpreter

`behavioral/interpreter/` represents arithmetic expressions as object trees.
Number, addition, and multiplication expressions implement `interpret` so the
tree can evaluate itself.

### Mediator

`behavioral/mediator/` routes chat messages through a central chat room
instead of letting users communicate directly. This reduces direct
dependencies between users.

### Memento

`behavioral/momento/` saves a text editor's state in a memento and restores it
through an editor history. The demo types `"Hello"`, saves the state, adds
`"World!"`, and then restores the earlier content.

### Observer

`behavioral/observer/` registers phone and TV observers with a weather station.
When the station updates its weather and notifies observers, each observer
receives the change.

### State

`behavioral/state/` moves a traffic-light manager between red, yellow, and
green state objects. Each state decides what happens when `request` is called.

### Strategy

`behavioral/strategy/` selects a payment algorithm at runtime. A payment
manager can switch among debit, MasterCard, and Visa strategies without
changing its own payment flow.

### Template Method

`behavioral/template/` defines a common export workflow in `DataExporter`.
CSV and JSON subclasses override specific formatting or file-writing steps
while reusing the template method's overall sequence.

### Visitor

`behavioral/visitor/` adds tax and shipping calculations without adding those
operations to every cart-item class. Book and electronics objects accept
visitor objects that calculate their own totals.

## Creational patterns

Creational patterns control how objects are constructed and how creation
logic is shared or restricted.

### Builder

`creational/builder/` uses a director and separate gaming/office builders to
construct complex `Computer` objects step by step. The demo prints both
configured computer variants.

### Factory

`creational/factory/` uses `CompanyFactory` to create Microsoft, Apple, or
Google-like company objects from ticker symbols. Unknown symbols raise
`ValueError`.

### Prototype

`creational/prototype/` clones a `Circle` instead of constructing a new one
from scratch. The demo creates a red circle and clones it with a blue color.

### Singleton

`creational/singleton/` uses a metaclass to ensure that `Singleton` returns the
same instance. The demo starts 1,000 threads and shows that all threads observe
the same singleton object.

## Structural patterns

Structural patterns compose classes and objects into larger, more flexible
structures.

### Adapter

`structural/adapter/` converts US and UK payment-gateway APIs to a common
payment adapter interface. Client code can process payments through either
gateway without knowing its original API.

### Bridge

`structural/bridge/` separates notification types from message-sending
implementations. Regular and urgent notifications can use email or SMS senders
independently.

### Composite

`structural/composite/` treats individual files and folders containing files
through a common component interface. A folder can calculate the total size
of all files it contains.

### Decorator

`structural/decorator/` wraps a SQL repository with an in-memory repository
that caches users. The cache decorator adds behavior without replacing the
underlying repository interface.

### Facade

`structural/facade/` exposes one `place_order` operation that coordinates
inventory, payment, and notification services. Client code does not need to
manage those subsystems separately.

### Flyweight

`structural/flyweight/` shares reusable tree-type data such as name, color,
and texture. The factory caches these intrinsic values, while each `Tree`
stores only its unique coordinates and a shared type reference.

### Proxy

`structural/proxy/` places a proxy in front of a report service. The proxy
caches the financial report so a second request can return the cached result
instead of calling the underlying service again.
