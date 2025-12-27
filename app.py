import streamlit as st
import pandas as pd

# ตั้งค่าหน้าจอ
st.set_page_config(page_title="Cafe POS System", layout="centered")

st.title("☕ Cafe Expense Calculator")
st.subheader("โปรแกรมคำนวณค่าใช้จ่ายและภาษี")

# 1. รายการเมนูสินค้า
menu = {
    "อเมริกาโน่ (Americano)": 55,
    "ลาเต้ (Latte)": 65,
    "คาปูชิโน่ (Cappuccino)": 65,
    "ชาเขียว (Green Tea)": 60,
    "เค้กช็อกโกแลต (Chocolate Cake)": 85,
    "ครัวซองต์ (Croissant)": 45
}

# 2. ส่วนการเลือกสินค้า
st.divider()
selected_item = st.selectbox("เลือกรายการอาหาร/เครื่องดื่ม", list(menu.keys()))
quantity = st.number_input("จำนวน", min_value=1, value=1)

if 'order_list' not in st.session_state:
    st.session_state.order_list = []

if st.button("เพิ่มลงในรายการสั่งซื้อ"):
    price = menu[selected_item]
    st.session_state.order_list.append({
        "รายการ": selected_item,
        "ราคาต่อหน่วย": price,
        "จำนวน": quantity,
        "รวม": price * quantity
    })

# 3. แสดงรายการที่สั่ง
if st.session_state.order_list:
    df = pd.DataFrame(st.session_state.order_list)
    st.table(df)
    
    total_raw = df["รวม"].sum()
    
    # 4. ส่วนลดและภาษี
    st.divider()
    discount_pct = st.slider("ส่วนลดสมาชิก (%)", 0, 20, 0)
    
    discount_amount = total_raw * (discount_pct / 100)
    after_discount = total_raw - discount_amount
    
    # คำนวณ VAT 7% (รวมใน)
    vat_amount = after_discount * (7/107)
    pre_vat = after_discount - vat_amount
    
    # 5. สรุปยอดเงิน
    col1, col2 = st.columns(2)
    with col1:
        st.write(f"**รวมเป็นเงิน:**")
        st.write(f"**ส่วนลด ({discount_pct}%):**")
        st.write(f"**ภาษีมูลค่าเพิ่ม (7%):**")
        st.markdown("### **ยอดสุทธิที่ต้องชำระ:**")
        
    with col2:
        st.write(f"{total_raw:,.2f} บาท")
        st.write(f"- {discount_amount:,.2f} บาท")
        st.write(f"{vat_amount:,.2f} บาท")
        st.markdown(f"### {after_discount:,.2f} บาท")

    # 6. รับเงินและทอนเงิน
    cash_received = st.number_input("รับเงินมา (บาท)", min_value=float(after_discount))
    change = cash_received - after_discount
    if cash_received > 0:
        st.success(f"เงินทอน: **{change:,.2f}** บาท")

    if st.button("ล้างรายการทั้งหมด"):
        st.session_state.order_list = []
        st.rerun()

else:
    st.info("กรุณาเลือกรายการอาหารเพื่อเริ่มการคำนวณ")
