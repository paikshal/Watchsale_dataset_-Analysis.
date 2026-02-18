# Smartwatch Buying Propensity Analysis ⌚📊

## 1. Project Objective (Maqsad Kya Hai?)
**Goal:** Company ek nayi Smartwatch launch kar rahi hai. Hamein pata lagana hai ki kaunse customers isse **khareedne mein sabse zyada interested** honge.

**Kyun? (Why?)**
- Agar hum sabko marketing message bhejenge, to kharcha bahut zyada hoga ($1.8 per person).
- Agar hum sirf un logon ko target karein jo *waqai* khareedna chahte hain, to hum **paisa bacha sakte hain** aur **profit badha sakte hain**.

---

## 2. Data Analysis Conclusion (Hamein Kya Mila?)
Humne 6000+ customers ka data study kiya aur ye patterns mile:

### 🧑 **Who is the Ideal Customer? (Kaun Khareed Raha Hai?)**
1.  **Age:** Young log (Avg Age: **31 years**) smartwatch mein zyada interested hain. Older log (Avg Age: 41) kam khareed rahe hain.
2.  **Gender:** **Males (23%)** smartwatch khareedne mein Females (7%) se **3 guna zyada** aage hain.
3.  **Region:** **Midlands** aur **North** ke log sabse zyada khareed rahe hain (High Propensity). **Scottish** log sabse kam.
4.  **Spending:** Shuru mein buyers ka spending *kam* dikh raha hai (kyunki wo young hain), par wo tech-savy hain.

---

## 3. Solution Approach (Humne Kaise Solve Kiya?)
Humne **Machine Learning** ka use kiya, specifically **Logistic Regression** model.

**Ye kya karta hai?**
- Ye model har customer ko ek **Score (0 se 1)** deta hai.
- **Score 0.9:** Bahut high chance hai ki ye banda khareedega.
- **Score 0.1:** Bahut kam chance hai.

Isse hum customers ki **Ranking** kar sakte hain.

---

## 4. Model Performance (Result Kaisa Raha?)
Model ne bahut achha perform kiya:

- **Accuracy:** **~85%** (Matlab 100 mein se 85 baar model sahi bhavishyavani karta hai).
- **Reliability (ROC Score):** **77%** (Model "Buyer" aur "Non-Buyer" mein fark kar pa raha hai).
- **Lift:** Agar hum model ki help se **Top 20%** customers ko target karein, to hum **60-70% asli buyers** ko pakad lenge. (Bina model ke sirf 20% hi milte).

---

## 5. Business Value & ROI (Fayda Kitna?)
- **Cost to Contact:** $1.8
- **Profit per Watch:** $112

**Recommendation:**
Model ke hisaab se hamein **Top 50-60% customers** ko message bhejna chahiye.
- Isse hum **Maximum Profit** kama payenge.
- Jo log bilkul interest nahi rakhte (Bottom 40%), un par paisa waste nahi hoga.

---

## 6. Conclusion
Ye analysis proof karta hai ki **Data-Driven Marketing** se hum company ka revenue badha sakte hain aur marketing budget waste hone se bacha sakte hain.
