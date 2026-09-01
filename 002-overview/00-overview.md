`0:00–0:20 — OVERVIEW`

Hi and welcome to the overview part of Getting Started with ICE Connect.

In this video we cover every service that ICE Connect has to offer. You will get a quick overview of each service and where to check status of the environments and lastly how to contact us for help.

`0:20–0:45 — WHY`

I belive it is good to understand what's available and why.

`0:45–1:15 — KUBERNETES`

First we cover Kubernetes, the platform for container-based applications. 

You can deploy your app here, and the platform handles scaling, restarts, and networking for you. It is the service we will use the most throughout this series.

I will cover:
 - what each cluster is and 
 - what you should choose, including edge nodes and why you should use an edge node.
 - and how to get up and running with a small example, in our case a simple dev environment

--


`1:15–1:45 — VIRTUAL MACHINES`

The next part will cover virtual machines, that will give you a full server to install and configure yourself. 

Use this option when you need full control over the OS and the environment, or when running something that doesn't fit in a container.

--


I will go through this service briefly, how to get up and running with a simple virtual machine.

`1:45–2:05 — BARE METAL (BEING DECOMMISSIONED)`

Regarding Bare metal servers, this service is about to be be decommissioned. so please don't start any new projects here.

I will not create any video tutorial regarding this topic.

`2:05–2:35 — S3 STORAGE`

And for our cloud storage (S3) is an object storage for files, images, backups, datasets, anything that isn't a database.

I will not create any video tutorial regarding this topic. 

Becauset there is much better tutorials covering object storage by other content creators if you like more information.

`2:35–3:05 — CODE REPOSITORY`

When it comes to Source Control Management. We offer GitLab as the code repository, where you can store your code. 

GitLab is a Git-based source controlled service, just like GitHub.

I will briefly go through this service, there are far better tutorials out there on how to use git.

`3:05–3:35 — CONTAINER REGISTRY`

We also offer a Container registry (in this case, Harbor) where you can store Docker images, after they are built. And where Kubernetes can pull images from  when deploying your application.

I will go through this service, what it is, how to use it in more detail.

`3:35–4:05 — STATUS`

Every service has a status page showing current status for each sevice. It is good to check it before troubleshooting yourself or sending a ticket, the issue might already be known to us. And we might be working on a solution.

Navigate  to  HELP -> STATUS

`4:05–4:35 — SUPPORT`

But if you need help? Use the contact form on our support page.

By naviagating to HELP -> SUPPORT -> and send us a question or feedback.

`4:35–5:00 — NEXT STEP`

Now you have the map. Next video we will go into Kubernetes for real, by first cloning the development repository and deploying our first container.

Thank you and see you in the next video.
