# Global Scope
x = 10

def outer():
    # Enclosing Scope
    y = 20
    
    def inner():
        # Local Scope
        z = 30
        print(f"Local: {z}, Enclosing: {y}, Global: {x}")
    
    inner()
    print(f"Enclosing: {y}, Global: {x}")

outer()
print(f"Global: {x}")

# LEGB Rule: Local, Enclosing, Global, Built-in
