import math

x1 = 0.6
x2 = -1.2
x3 = 0.3
w1 = 0.5
w2 = -0.25
w3 = 1.0
b = -0.1

def weighsum(x1, x2, x3, w1, w2, w3, b):
    return x1*w1 + x2*w2 + x3*w3 + b
def perceptron(z):
    if z >= 0:
        return 1
    else:
        return 0
    
def sigmoid(z):
    return 1 / (1 + math.exp(-z))

p1 = [1.0,0.0,0.0]
z1 = weighsum(p1[0], p1[1], p1[2], w1, w2, w3, b)
print("Input P1:", p1)
print("Weighed Sum (z):", z1)
print("Perceptron Output:", perceptron(z1))
print("Sigmoid Output:", sigmoid(z1))

p2 = [0.0,1.0,0.0]
z2 = weighsum(p2[0], p2[1], p2[2], w1, w2, w3, b)
print("Input P2:", p2)
print("Weighed Sum (z):", z2)
print("Perceptron Output:", perceptron(z2))
print("Sigmoid Output:", sigmoid(z2))

p3 = [0.0,0.0,1.0]
z3 = weighsum(p3[0], p3[1], p3[2], w1, w2, w3, b)
print("Input P3:", p3)
print("Weighed Sum (z):", z3)
print("Perceptron Output:", perceptron(z3))
print("Sigmoid Output:", sigmoid(z3))

p4 = [0.5,-0.5,0.2]
z4 = weighsum(p4[0], p4[1], p4[2], w1, w2, w3, b)
print("Input P4:", p4)
print("Weighed Sum (z):", z4)
print("Perceptron Output:", perceptron(z4))
print("Sigmoid Output:", sigmoid(z4))