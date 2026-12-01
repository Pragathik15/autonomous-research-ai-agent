import streamlit as st

st.set_page_config(page_title="Autonomous AI Research Agent", page_icon="🤖")
st.title("🤖 Autonomous AI Research Agent")
st.caption("Powered by CrewAI - Multi-Agent Research System")

topic = st.text_input("Research Topic? Ex: Future of AI in India", "")

if st.button("Start Research 🚀"):
    if not topic:
        st.warning("Please enter a topic first!")
    else:
        with st.spinner("Agents are working... Researcher + Writer..."):
            try:
                from crewai import Agent, Task, Crew, LLM

                llm = LLM(
                   model="gemini/gemini-3.5-flash-lite",
                   api_key=st.secrets["GEMINI_API_KEY"],
                   api_base="https://generativelanguage.googleapis.com/v1beta/openai/"

                )

                researcher = Agent(
                    role="Senior Researcher",
                    goal=f"Do deep research on {topic}",
                    backstory="You are an expert researcher",
                    llm=llm, verbose=True
                )

                writer = Agent(
                    role="Writer",
                    goal=f"Write a clear report on {topic}",
                    backstory="You are an expert writer",
                    llm=llm, verbose=True
                )

                research_task = Task(
                    description=f"Research {topic} in detail and collect key points, trends and facts.",
                    expected_output="Detailed research notes with key points",
                    agent=researcher
                )

                writing_task = Task(
                    description=f"Write a well-structured report on {topic} using the research notes.",
                    expected_output="A complete research report in markdown format",
                    agent=writer
                )

                crew = Crew(
                    agents=[researcher, writer],
                    tasks=[research_task, writing_task],
                    verbose=True
                )

                result = crew.kickoff()
                st.success("Research Completed!")
                st.markdown(result)

            except Exception as e:
                st.error(f"Error: {e}")
