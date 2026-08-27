import numpy as np
import matplotlib.pyplot as plt
print ("nurit")

def first_order_polymer_kinetics(C0, k, t):
    """
    מתאר את ההתדרדרות הקינטית של פולימר ממסדר ראשון.
    
    C0: ריכוז התחלתי
    k: קבוע קצב מסדר ראשון
    t: וקטור של זמנים (array-like)
    
    מחזיר: ריכוזים בכל נקודת זמן
    """
    C = C0 * np.exp(-k * t)
    return C

# דוגמה לשימוש:
C0 = 1.0  # ריכוז התחלתי (יחידות שרירותיות)
k = 0.2   # קבוע קצב (1/יחידות זמן)
t = np.linspace(0, 20, 100)  # טווח זמן

C = first_order_polymer_kinetics(C0, k, t)

plt.plot(t, C)
plt.title("קינטיקה של פולימרים מסדר ראשון")
plt.xlabel("זמן")
plt.ylabel("ריכוז פולימר")
plt.grid()
plt.show()