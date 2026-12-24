# Power Platform Copilot

**Estimated Duration:** 8 Hours

## 📘 Workshop Scenario

Contoso Real Estate is a growing real estate agency whose agents schedule many property showings every week. The team tracks showings in spreadsheets and emails, approves requests by hand, and checks details such as the weather before visits in separate tools. This slows the team down and leads to missed or unconfirmed showings. In this workshop, you'll help Contoso Real Estate use Microsoft Power Platform and Copilot to build an app that manages showings, automate the approval of showing requests, create an agent that answers questions with live weather data, and share flows so that the whole team can work together.

## 📖 Overview

This lab gives you hands-on experience with Microsoft Power Platform, a set of tools for building apps, automations, and agents with little or no code. You'll use Copilot, Microsoft's AI assistant, to create a canvas app and its Dataverse table in Power Apps by describing your data in plain language. You'll build approval and email flows in Power Automate, create an agent in Microsoft Copilot Studio that calls an agent flow to get real-time weather, take a read-only tour of a flow built from a template, and share a cloud flow with other people.

## 🎯 Objectives

This lab is designed to give you hands-on experience building apps, flows, and agents with Copilot in Microsoft Power Platform. Upon completion of this workshop, you will be able to:

- **Create an app with Copilot in Power Apps:** Describe your data in plain language, and turn it into a working app.
- **Create an approval flow in Power Automate:** Send a request for approval, and update a record based on the response.
- **Build an agent in Microsoft Copilot Studio:** Create an agent that answers questions with live weather data.
- **Understand a flow built from a template:** Follow a read-only tour of a ready-made flow.
- **Share a cloud flow:** Add a co-owner, and send a copy of a flow.

### 🗂️ Lab Modules

Complete the modules in order, because later modules use the environment and the app that you create in Module 1.

| Module | What you do |
|---|---|
| **Module 1** | Create a canvas app with Copilot in Power Apps |
| **Module 2** | Create an approval flow in Power Automate |
| **Module 3** | Build a weather agent in Microsoft Copilot Studio |
| **Module 4** | Explore a cloud flow built from a template (Read Only) |
| **Module 5** | Share a cloud flow |

## ⚙️ Prerequisites

- **Lab account:** The lab provides a Microsoft work account. You don't need your own.
- **Basic knowledge of Power Platform:** Some familiarity with Power Apps, Power Automate, and Microsoft Copilot Studio helps, but it isn't required.
- **Copilot Studio trial:** In Module 3, you sign up for a free trial. The sign-up form asks for your job title, company name, and a work phone number.

## 🏗️ Architecture

Everything in this workshop runs in a Power Platform environment, with your data stored in Microsoft Dataverse. In Power Apps, Copilot turns your plain-language description into the **RealEstateShowing** Dataverse table and a canvas app that agents use to add and update showings. When a new showing is added to the table, a Power Automate cloud flow sends an approval request through the Approvals service, writes the decision back to the **Is Confirmed** column, and emails the client through Office 365 Outlook. In Microsoft Copilot Studio, an agent asks the user for a region and calls an agent flow that uses the MSN Weather connector to return the current temperature in the conversation. Finally, you share a cloud flow inside a solution, by adding a co-owner and by sending a copy, so that other members of the team can reuse it.

## 🖼️ Architecture Diagram

![Architecture diagram: from the lab VM, you use a Power Platform environment where Power Apps, Dataverse, approval and agent flows, and Copilot Studio connect to Outlook, Approvals, Teams, MSN Weather, and another user](../Media/architecture-diagram.svg)


## 🔍 Explanation of Components

In this lab, you will work with several key components:

- **Power Apps**: A low-code platform for building apps. With Copilot in Power Apps, you describe your data and requirements in natural language, and Copilot generates the table and a canvas app that you can then customize in Power Apps Studio.
- **Microsoft Dataverse**: The secure, cloud-based data platform that stores the **RealEstateShowing** table used by the app and the flows.
- **Power Automate**: A service for building automated workflows. You use cloud flows with Dataverse triggers, approvals, conditions, and Outlook actions to process showing requests and notify clients.
- **Approvals**: A Power Automate capability that sends approval requests to reviewers and returns their response so that the flow can act on it.
- **Microsoft Copilot Studio**: A platform for building agents. You create an agent and a topic that collect user input and call an agent flow to return live data in the conversation.
- **MSN Weather connector**: A connector that returns current weather conditions for a location, used by the agent flow in Module 3.
- **Solutions**: Containers that package Power Platform components, such as cloud flows, so that you can manage, share, and move them between environments.

## 🚀 Getting Started with the Lab

Welcome to the **Power Platform Copilot** workshop! In this hands-on lab, you'll use Copilot in Power Apps to build an app, automate showing approvals with Power Automate, create a weather agent in Microsoft Copilot Studio, explore a flow built from a template, and share a cloud flow. Follow the step-by-step instructions to gain practical experience with Microsoft Power Platform and Copilot.

### 🖥️ Accessing Your Lab Environment

After the environment is set up, your browser loads a virtual machine (VM) on the left and the lab guide on the right. Use the virtual machine throughout the workshop to perform the lab. You can use the page numbers at the bottom of the lab guide to switch between modules.

   ![Screenshot of the lab page with the virtual machine on the left and the lab guide on the right, with the Guide tab highlighted](../Media/GS-v2-01.png)

### 🧭 Virtual Machine & Lab Guide

Your virtual machine is your workhorse throughout the workshop. The lab guide is your roadmap to success.

### 🔎 Exploring Your Lab Resources

To get a better understanding of your lab resources and credentials, navigate to the **Environment** details tab.

   ![Screenshot of the Environment tab with the lab credentials](../Media/env-1.png)

   > **Note:** The **Temporary Access Pass** on the **Environment** tab is a time-limited code that you use instead of a password when you sign in.

### 🧰 Lab Guide Toolbar

The toolbar at the top of the lab guide gives you quick access to helpful tools:

- **Outline**: View the structure of the lab guide and jump directly to any section.
- **Search (Ctrl+K)**: Search the lab guide for keywords, steps, or resource names.
- **My values**: Quickly view the lab-specific values (such as usernames and IDs) used in the instructions.
- **Reading preferences**: Customize how the lab guide is displayed for comfortable reading.
- **Keyboard shortcuts**: View the available shortcuts to navigate the lab faster.

   ![Animation of the lab guide toolbar that shows Outline, Search, My values, Reading preferences, and Keyboard shortcuts in turn](../Media/GS-v2-guide-toolbar.gif)

### 🎛️ Top Bar Controls

The bar at the top of the lab environment shows the remaining lab time and provides the following controls:

- **Text size (A ↕)**: Zoom the lab guide text in or out.
- **Layout**: Change where the lab guide is placed relative to the virtual machine (for example, **Guide in a new window**).
- **Help**: Access help resources for the lab environment.
- **Reload Instance**: Reload your lab instance if the virtual machine becomes unresponsive.
- **Language**: Change the display language of the lab interface (available under **More** on smaller screens).

   ![Animation of the lab page toolbar that shows the timer, Text size, Layout, Help, Reload Instance, and More in turn](../Media/GS-v2-lab-toolbar.gif)

### 💻 Virtual Machine Toolbar

Select the arrow at the top of the virtual machine to open its toolbar:

- **Clipboard**: Copy text to and from the virtual machine.
- **Keys**: Send keyboard shortcuts, such as **Ctrl+Alt+Del**, to the virtual machine.
- **Display size**: Change the resolution of the virtual machine display.
- **Reconnect**: Reconnect to the virtual machine if the session drops.
- **Full screen**: Open the virtual machine in full screen.
- **Power**: Restart the virtual machine.

   ![Animation of the virtual machine toolbar that shows Clipboard, Keys, Ctrl+Alt+Del, display size, Reconnect, Full screen, and Power in turn](../Media/GS-v2-vm-toolbar.gif)

### 🔄 Managing Your Virtual Machine

Feel free to **Start, Restart, or Stop (2)** your virtual machine as needed from the **Resources (1)** tab. Your experience is in your hands!

   ![Screenshot of the Resources tab with the virtual machine actions highlighted](../Media/GS-v2-03.png)

### 📕 Collapse the Lab Guide

To get more space for your virtual machine, select the **Hide guide (>>)** icon in the top-right corner of the lab guide. The virtual machine expands to fill the space. To bring the lab guide back, select the **Guide** (book) icon on the right edge of the page.

   ![Animation that shows the lab guide open, hidden with the Hide guide icon, and opened again with the Guide icon](../Media/GS-v2-collapse.gif)

### ↔️ Resize the Virtual Machine View

Use the **slider (three vertical dots)** located between the **Virtual Machine** and the **Lab Guide** panes to adjust the display size, allowing you to customize the layout based on your preference.

   ![Animation that shows the slider dragged left to widen the lab guide, and dragged right to widen the virtual machine](../Media/GS-v2-resize.gif)

## 🔐 Sign in with Your Lab Account

1. On the virtual machine desktop, open **Azure Portal**.

   ![Screenshot of the virtual machine desktop with the Azure Portal icon highlighted](../Media/GS-v2-05.png)

1. On the **Sign in** page, enter the following username **(1)**, and then select **Next (2)**:

   - **Email/Username:** <inject key="AzureAdUserEmail" enableCopy="true"/>

     ![Screenshot of the Sign in page with the username box and Next highlighted](../Media/a-3.png)

1. On the **Enter Temporary Access Pass** page, enter the following pass **(1)**, and then select **Sign in (2)**:

   - **Temporary Access Pass:** <inject key="AzureAdUserPassword" enableCopy="true"/>

     ![Screenshot of the Enter Temporary Access Pass page with the pass box and Sign in highlighted](../Media/a-4.png)

1. If the **Stay signed in?** message appears, select **No**.

   ![Screenshot of the Stay signed in message with No highlighted](../Media/a-5.png)

1. If the **Welcome to Microsoft Azure** message appears, select **Maybe later**.

 > [!IMPORTANT]<br>
 > **For a smoother experience during the hands-on lab, it's important to thoroughly review both the instructions and the accompanying notes. This will help you navigate through the tasks with ease and confidence.**

## 📞 Support Contact

The CloudLabs support team is available 24/7, 365 days a year, via email and live chat to ensure seamless assistance at any time. We offer dedicated support channels tailored specifically for both learners and instructors, ensuring that all your needs are promptly and efficiently addressed.

Learner Support Contacts:

- **Email Support**: cloudlabs-support@spektrasystems.com
- **Live Chat Support**: https://cloudlabs.ai/labs-support

Now, click on **Next** from the lower right corner to move on to the next page.

![Screenshot of the page controls with Next highlighted](../Media/img-01-13.png)

## 🎉 Happy Learning!!
