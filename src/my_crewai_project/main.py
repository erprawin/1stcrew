from my_crewai_project.crew import MyCrew

if __name__ == '__main__':
    inputs = {
        'topic': 'AI Agents'
    }
    result = MyCrew().crew().kickoff(inputs=inputs)
    print(result)