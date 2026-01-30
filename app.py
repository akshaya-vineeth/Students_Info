import streamlit as st
import pandas as pd
import mysql.connector




def get_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="password",
        database="tekworks_db"
    )



def create_user(name, age):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO students_info (name, age) VALUES (%s, %s)",
        (name, age)
    )
    conn.commit()
    conn.close()


def read_users():
    conn = get_connection()
    df = pd.read_sql("SELECT * FROM students_info", conn)
    conn.close()
    return df


def update_user(user_id, name, age):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        "UPDATE students_info SET name=%s, age=%s WHERE id=%s",
        (name, age, user_id)
    )
    conn.commit()
    conn.close()


def delete_user(user_id):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        "DELETE FROM students_info WHERE id=%s",
        (user_id,)
    )
    conn.commit()
    conn.close()




st.title("Students Information Page")

menu = st.sidebar.selectbox("Action", ["CREATE", "READ", "UPDATE", "DELETE"])




if menu == "CREATE":
    st.subheader("Create Student")

    name = st.text_input("Name")
    age = st.number_input("Age", min_value=0, step=1)

    if st.button("Add Student"):
        if not name.strip():
            st.error("Name is required")
        else:
            create_user(name.strip(), age)
            st.success("Student added successfully")



elif menu == "READ":
    st.subheader("All Students")
    df = read_users()

    if df.empty:
        st.info("No records found")
    else:
        st.dataframe(df, use_container_width=True)



elif menu == "UPDATE":
    st.subheader("Update Student")

    df = read_users()

    if df.empty:
        st.warning("No students to update")
    else:
        st.dataframe(df, use_container_width=True)

        user_id = st.selectbox("Select Student ID", df["id"])
        selected = df[df["id"] == user_id].iloc[0]

        new_name = st.text_input("Name", selected["name"])
        new_age = st.number_input(
            "Age", min_value=0, step=1, value=int(selected["age"])
        )

        if st.button("Update Student"):
            if not new_name.strip():
                st.error("Name cannot be empty")
            else:
                update_user(user_id, new_name.strip(), new_age)
                st.success("Student updated successfully")


elif menu == "DELETE":
    st.subheader("Delete Student")

    df = read_users()

    if df.empty:
        st.warning("No students to delete")
    else:
        st.dataframe(df, use_container_width=True)

        user_id = st.selectbox("Select Student ID", df["id"])

        if st.button("Delete Student"):
            delete_user(user_id)
            st.warning("Student deleted")
