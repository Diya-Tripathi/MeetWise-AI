"""Dataset builder for MeetWise AI."""

import pandas as pd
import os


def create_dataset():

    data = {

        # ACTION: 50 examples
        "sentence": [

            "Diya will prepare the project documentation.",
            "Ankit will complete the frontend development.",
            "Rohan is responsible for software testing.",
            "The team will submit the report by Friday.",
            "Priya will design the presentation slides.",
            "The developer will fix the login issue.",
            "Ankit will update the database schema.",
            "Rohan will prepare the testing report.",
            "Diya will coordinate with the design team.",
            "The team will review the project next week.",
            "The marketing team will prepare a campaign.",
            "The manager will contact the client.",
            "Priya will update the project timeline.",
            "The developers will complete the API integration.",
            "Rohan will verify the application performance.",
            "The team will conduct a final review.",
            "Ankit will upload the source code.",
            "Diya will share the meeting notes.",
            "The designer will create a new dashboard.",
            "The team will prepare the final demonstration.",

            "The development team will finish the authentication module.",
            "Priya will send the updated proposal to the client.",
            "Ankit needs to complete the payment integration.",
            "Rohan will check the application for bugs.",
            "The project manager will assign tasks to the team.",
            "Diya will organize the next project meeting.",
            "The team needs to update the documentation.",
            "The frontend developer will improve the navigation menu.",
            "The backend team will optimize the database queries.",
            "The testing team will verify the latest software build.",
            "Priya is responsible for preparing the budget report.",
            "Ankit will create the required database tables.",
            "The team will deploy the application next Monday.",
            "Rohan needs to prepare test cases for the new feature.",
            "The designer will share the revised interface.",
            "The developers will implement the search functionality.",
            "Diya will collect feedback from the participants.",
            "The team must complete the assigned tasks before the deadline.",
            "The administrator will provide access to the new system.",
            "The technical team will configure the application server.",
            "Priya will review the updated presentation.",
            "Ankit will investigate the reported software bug.",
            "The team will prepare a progress report.",
            "Rohan will test the mobile application.",
            "The project lead will schedule individual discussions.",
            "The developers need to improve the loading speed.",
            "Diya will distribute the meeting minutes.",
            "The team will complete the pending documentation.",
            "The support team will respond to customer queries.",
            "The engineer will install the latest software update.",

            # DECISION: 50 examples

            "The team approved the new design.",
            "The team decided to use Python.",
            "The database selection was finalized.",
            "The company agreed to extend the deadline.",
            "The team selected React for frontend development.",
            "The project will use MySQL as its database.",
            "The manager approved the proposed budget.",
            "The team decided to postpone the launch.",
            "The client accepted the revised proposal.",
            "The team agreed to conduct weekly meetings.",
            "The development team selected Flask for the backend.",
            "The new feature was approved by the manager.",
            "The team chose cloud hosting for deployment.",
            "The project deadline was officially confirmed.",
            "The committee approved the final presentation.",
            "The team decided to remove the unused feature.",
            "The company selected a new service provider.",
            "The proposed workflow was accepted.",
            "The team agreed to follow the revised schedule.",
            "The project scope was finalized.",

            "The team decided to prioritize customer feedback.",
            "The manager approved the additional development resources.",
            "The company agreed to adopt the new software.",
            "The team selected PostgreSQL for data storage.",
            "The client confirmed the final requirements.",
            "The committee decided to organize another review.",
            "The team approved the revised project plan.",
            "The developers agreed to use an agile workflow.",
            "The management chose the second proposal.",
            "The team decided to release the update in January.",
            "The project lead approved the task distribution.",
            "The team agreed to use automated testing.",
            "The company finalized its partnership with the vendor.",
            "The client selected the premium service package.",
            "The team decided to redesign the dashboard.",
            "The proposed budget was accepted by management.",
            "The team confirmed the new meeting schedule.",
            "The developers chose to replace the existing framework.",
            "The manager approved the hiring request.",
            "The team agreed to conduct a user survey.",
            "The final product design was approved.",
            "The organization decided to expand the project.",
            "The team selected the most suitable candidate.",
            "The company approved the security upgrade.",
            "The project committee finalized the implementation strategy.",
            "The team decided to continue with the current approach.",
            "The client agreed to the updated payment terms.",
            "The board approved the annual development plan.",
            "The team confirmed the selected project architecture.",
            "The department decided to introduce a new workflow.",

            # RISK: 50 examples

            "The project may be delayed.",
            "The testing process is behind schedule.",
            "There is a risk of missing the deadline.",
            "The server may fail during deployment.",
            "The project faces a shortage of resources.",
            "The current budget may not be sufficient.",
            "The software could experience performance issues.",
            "The delivery date may be affected by delays.",
            "There is a concern about data security.",
            "The project may exceed its estimated cost.",
            "The team is concerned about the server capacity.",
            "The development schedule is at risk.",
            "The system may become unavailable during migration.",
            "There could be compatibility issues with older devices.",
            "The project is facing unexpected technical difficulties.",
            "The client may reject the current design.",
            "The team might not complete testing on time.",
            "There is a possibility of data loss.",
            "The application may not support all browsers.",
            "The project deadline may be missed.",

            "The lack of resources could affect project delivery.",
            "The server capacity may be insufficient for increased traffic.",
            "There is a possibility of unexpected maintenance costs.",
            "The integration process could introduce security vulnerabilities.",
            "The project may face delays due to vendor dependencies.",
            "The application performance could decrease under heavy traffic.",
            "The team is concerned about the reliability of the external API.",
            "The software release may be postponed because of technical problems.",
            "There is a risk of exceeding the allocated budget.",
            "The system migration could disrupt existing services.",
            "The project could be affected by staff availability.",
            "The database may not handle the expected workload.",
            "The team may struggle to meet the revised schedule.",
            "There is a concern about incomplete security testing.",
            "The deployment could fail if the configuration is incorrect.",
            "The project may experience additional development costs.",
            "The third-party service could become unavailable.",
            "The current infrastructure may not support future expansion.",
            "The team is worried about the approaching deadline.",
            "There could be delays because of pending client feedback.",
            "The software may contain undiscovered defects.",
            "The project could face compliance-related challenges.",
            "There is a risk of inaccurate data during migration.",
            "The new update may affect existing application features.",
            "The team may not have enough time for final testing.",
            "The vendor's delayed delivery could affect the project.",
            "The application could experience unexpected downtime.",
            "There is a concern about increasing maintenance requirements.",
            "The project may be delayed due to external dependencies.",
            "The current solution might not meet performance expectations.",

            # ISSUE: 50 examples

            "The client approval is still pending.",
            "The API integration is blocked.",
            "The requirements are unclear.",
            "The team is waiting for the final design.",
            "The database issue remains unresolved.",
            "The required information has not been received.",
            "The testing results need clarification.",
            "The access permission is still pending.",
            "The team is unable to access the server.",
            "The payment confirmation is yet to be received.",
            "The project requirements need clarification.",
            "The deployment process is blocked.",
            "The final report has not been submitted.",
            "The team is waiting for approval from management.",
            "The software bug is still unresolved.",
            "The client feedback has not been received.",
            "The required documents are missing.",
            "The team cannot proceed without authorization.",
            "The server configuration is still incomplete.",
            "The issue needs further investigation.",

            "The login problem has not been resolved.",
            "The team is waiting for database access.",
            "The client has not confirmed the requirements.",
            "The final design is yet to be approved.",
            "The payment gateway integration remains incomplete.",
            "The required software license has not been provided.",
            "The team needs clarification about the project scope.",
            "The testing environment is currently unavailable.",
            "The API documentation is missing.",
            "The application is unable to connect to the database.",
            "The approval process is still pending.",
            "The team is waiting for the vendor's response.",
            "The reported error has not been fixed.",
            "The project requirements are not yet finalized.",
            "The required access permission has not been provided.",
            "The deployment credentials are unavailable.",
            "The team has not received the updated files.",
            "The database connection problem remains unresolved.",
            "The client has not responded to the proposal.",
            "The development team is blocked by an external dependency.",
            "The testing process cannot continue without the latest build.",
            "The team is waiting for confirmation from the manager.",
            "The issue with the user interface is still pending.",
            "The required configuration details are unclear.",
            "The software installation has not been completed.",
            "The team is unable to reproduce the reported error.",
            "The final approval is yet to be confirmed.",
            "The access request has not been processed.",
            "The team needs additional information before proceeding.",
            "The technical issue is awaiting further investigation.",

            # DISCUSSION: 50 examples

            "The team discussed weekly progress.",
            "The meeting covered project updates.",
            "The participants discussed the new requirements.",
            "The team reviewed the current development status.",
            "The discussion focused on improving performance.",
            "The team talked about the client feedback.",
            "The participants shared their suggestions.",
            "The meeting included a discussion about the budget.",
            "The team discussed possible improvements.",
            "The manager explained the project objectives.",
            "The team reviewed the previous meeting notes.",
            "The participants discussed the upcoming launch.",
            "The meeting focused on team coordination.",
            "The developers discussed the application architecture.",
            "The team talked about the testing strategy.",
            "The discussion covered customer satisfaction.",
            "The participants reviewed the project timeline.",
            "The team discussed the marketing strategy.",
            "The meeting covered the latest business updates.",
            "The group discussed the available solutions.",

            "The team discussed the challenges faced during development.",
            "The participants shared updates about their assigned work.",
            "The meeting focused on the upcoming product release.",
            "The developers discussed different database options.",
            "The team reviewed customer expectations.",
            "The discussion covered the current project workflow.",
            "The participants exchanged ideas about the new feature.",
            "The meeting included a review of the design concepts.",
            "The team discussed ways to improve communication.",
            "The manager presented an overview of the project.",
            "The participants discussed the latest industry trends.",
            "The team reviewed the application interface.",
            "The discussion focused on improving team productivity.",
            "The meeting covered the progress of ongoing tasks.",
            "The developers discussed the technical requirements.",
            "The team talked about future project opportunities.",
            "The participants reviewed the available resources.",
            "The meeting focused on understanding user needs.",
            "The team discussed the feedback received from customers.",
            "The manager explained the updated project objectives.",
            "The discussion covered the proposed system architecture.",
            "The participants shared their views on the new workflow.",
            "The team reviewed the project's overall performance.",
            "The meeting included a discussion about resource planning.",
            "The developers discussed possible interface improvements.",
            "The team explored different approaches to the problem.",
            "The participants discussed the next development phase.",
            "The meeting covered the latest testing updates.",
            "The team discussed the progress of the implementation.",
            "The group reviewed the main points of the presentation."

        ],

        # CATEGORY LABELS: 50 examples per category

        "category": (

            ["action"] * 50
            + ["decision"] * 50
            + ["risk"] * 50
            + ["issue"] * 50
            + ["discussion"] * 50

        )
    }

    df = pd.DataFrame(data)

    folder = os.path.dirname(__file__)

    output_path = os.path.join(
        folder,
        "meeting_dataset.csv"
    )

    df.to_csv(output_path, index=False)

    print("\nMEETWISE AI DATASET BUILDER")
    print("-" * 40)

    print("\nDataset created successfully!")

    print("\nTotal examples:", len(df))

    print("\nCategory distribution:")
    print(df["category"].value_counts())

    print("\nDataset saved at:", output_path)


if __name__ == "__main__":
    create_dataset()