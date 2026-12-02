import streamlit as st

import plotly.express as px

from modules.monitor import get_system_info

st.set_page_config(
    page_title="OScope",
    page_icon="💻",
    layout="wide"
)

st.title("💻 OScope")
st.subheader("System Resource Monitoring Dashboard")

st.write("Monitor your computer's performance.")

# Get system information
data = get_system_info()

# Display resource usage
c1, c2, c3 = st.columns(3)

c1.metric("CPU Usage", f"{data['cpu']}%")
c2.metric("RAM Usage", f"{data['ram']}%")
c3.metric("Disk Usage", f"{data['disk']}%")

st.divider()

# Display resource graph
st.subheader("Resource Utilization")

df = pd.DataFrame({
    "Resource": ["CPU", "RAM", "Disk"],
    "Usage": [
        data["cpu"],
        data["ram"],
        data["disk"]
    ]
})

fig = px.bar(
    df,
    x="Resource",
    y="Usage",
    color="Resource",
    range_y=[0, 100],
    title="System Resource Usage"
)

st.plotly_chart(fig, use_container_width=True)

st.success("System monitoring is working!")