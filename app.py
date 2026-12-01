import streamlit as st

st.set_page_config(page_title="Autonomous AI Research Agent", page_icon="🤖")
st.title("🤖 Autonomous AI Research Agent")
st.caption("Ninna manam chesina CrewAI Agent - Ippudu App ayindi!")

topic = st.text_input("Research Topic enti? Ex: Future of AI in India", "")

if st.button("Research Start Cheyyi 🚀"):
    if not topic:
        st.warning("Topic pettu ra mundu!")
    else:
        with st.spinner("Agents pani chestunnaru... Researcher + Writer..."):
            try:
                from crewai import Agent, Task, Crew
                from langchain_google_genai import ChatGoogleGenerativeAI

                llm = ChatGoogleGenerativeAI(
                    model="gemini-1.5-flash",
                    google_api_key=st.secrets["GEMINI_API_KEY"]
                )

                researcher = Agent(
                    role="Senior Researcher",
                    goal=f"{topic} meeda deep research cheyyi",
                    backstory="Nuvvu expert researcher vi",
                    llm=llm, verbose=True
                )
                writer = Agent(
                    role="Writer",
                    goal=f"{topic} meeda clear report rayi",
                    backstory="Nuvvu simple ga rayagalige writer vi",
                    llm=llm, verbose=True
                )

                task1 = Task(description=f"{topic} gurinchi 10 points research cheyyi", expected_output="Detailed points", agent=researcher)
                task2 = Task(description=f"Research ni chusi final report rayi, simple ga", expected_output="Final Report", agent=writer)

                crew = Crew(agents=[researcher, writer], tasks=[task1, task2], verbose=True)
                result = crew.kickoff()

                st.success("Research Complete!")
                st.markdown("### 📋 Final Report")
                st.write(result)
            except Exception as e:
                st.error(f"Error: {e}")
