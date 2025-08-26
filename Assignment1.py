#Prologue Comments
# Title: EECS 348 Assignment 1
# Description: Email prioritization program in Python using MaxHeap

# Inputs: Assignment1_Test_File.txt
# Outputs: The number of unread emails, the information of the next email

# Collaborators: None
# Sources: NoobCoder on YouTube, GeeksForGeeks, ChatGPT

# Author: Marie Biernacki
# Creation Date: August 22, 2025


# create a priority map dictionary to ensure the highest priority is displayed first when adding to the Max Heap
# Boss receives a value of 5 (highest priority), Subordinate receives a value of 4, etc
# SOURCE: ChatGPT
priorityMap = {
    "Boss": 5,
    "Subordinate": 4,
    "Peer": 3,
    "ImportantPerson": 2,
    "OtherPerson": 1,
}


# create the maxHeap class to maintain the priority queue and the methods associated with it
# SOURCES: For creating the maxHeap class,
# I used a combination of NoobCoder on YouTube, GeeksForGeeks, ChatGPT, and my own knowledge
class maxHeap:

    # constructor to create the heap
    # SOURCE: NoobCoder
    def __init__(self):
        # initiates an empty list to store the heap elements -- aka the priority queue
        self.heap = []

    # Below functions return the node's parent index, left child index, and right child index
    # SOURCE: NoobCoder
    def getParentIndex(self, index):
        # index = the node that you want to obtain the parent index for
        # returns the index of the parent
        return (index - 1) // 2

    def getLeftChildIndex (self, index):
        # index = the node that you want to obtain the left child index for
        # returns the index of the left child
        return 2 * index + 1

    def getRightChildIndex (self, index):
        # index = the node that you want to obtain the right child index for
        # returns the index of the right child
        return 2 * index + 2

    # Below functions check whether node has a parent, left child, or right child
    # SOURCE: NoobCoder
    def hasParent(self, index):
        # index = the node that you want to check whether it has a parent
        # returns true or false based on if the index is >= 0
        # if true, the node has a parent (and is not the root node)
        return self.getParentIndex(index) >= 0

    def hasLeftChild(self, index):
        # index = the node that you want to check whether it has a left child
        # returns true or false based on if left child index is less than the size of the heap
        # if true, then the node has a left child
        # --- if false, the node cannot have a left child because that means the index is larger than the size of the heap, which is impossible
        return self.getLeftChildIndex(index) < self.size()

    def hasRightChild(self, index):
        # index = the node that you want to check whether it has a right child
        # returns true or false based on if right child index is less than the size of the heap
        # if true, then the node has a right child
        # --- if false, the node cannot have a right child because that means the index is larger than the size of the heap, which is impossible
        return self.getRightChildIndex(index) < self.size()

    # function to return the current size of the heap -- aka, how many nodes are still in the priority queue
    # SOURCE: Myself
    def size(self):
        # using len() function on list to obtain the size of the list
        return len(self.heap)

    # function to return the contents at the root node
    # SOURCE: ChatGPT
    def peek(self):
        # returns the root element (index 0) if the heap is not empty
        # otherwise returns nothing
        return self.heap[0] if self.heap else None

    # function to swap two different nodes; used in heapifyUp and heapifyDown
    # in order to maintain the correct priority queue order
    # SOURCE: ChatGPT, NoobCoder
    def swap(self, index1, index2):
        # temporarily store the value at index1
        temp = self.heap[index1]
        # assign the value at index2 to index1
        self.heap[index1] = self.heap[index2]
        # assign the original value at index1 (stored in temp) to index2
        self.heap[index2] = temp

    # function to insert a new node
    # SOURCE: ChatGPT, NoobCoder
    def push(self, item):
        # add the new item to the end of the heap, then restore the heap by calling heapifyUp
        self.heap.append(item)
        # the index of the added item is self.size() - 1 because it was added to the "end" of the heap
        # therefore, we pass this index into heapifyUp to move the item to the correct location in the heap
        self.heapifyUp(self.size() - 1)

    # function to remove and return the root node (aka the "top" node)
    # SOURCE: ChatGPT
    def pop(self):
        # check whether the heap is empty, if yes, there is nothing to remove
        if not self.heap:
            return None

        # check if the size of the heap is equal to 1 (there is only 1 element)
        if self.size() == 1:
            # remove and return that element
            return self.heap.pop()

        # otherwise, store the root element in a temporary variable
        root = self.heap[0]
        # replace the root with the last element in the heap (obtained using pop function on the list)
        self.heap[0] = self.heap.pop()
        # maintain the priority queue order by calling heapifyDown to move the new root to the correct position
        self.heapifyDown(0)

        # return the original root
        return root

    # function to preserve max-heap when adding a new node
    # SOURCE: ChatGPT, NoobCoder
    def heapifyUp(self, index):
        # move the node at the given index "up" the tree until the heap is restored
        # aka, while the node at the index has a parent AND the node is greater than the parent, perform the following:
        while self.hasParent(index) and self.heap[index] > self.heap[self.getParentIndex(index)]:
            # call the previously defined swap function to swap the node with the parent
            self.swap(index, self.getParentIndex(index))
            # update the index pointer to the parent's index
            index = self.getParentIndex(index)

    # function to preserve max-heap when removing the root node
    # SOURCE: ChatGPT, NoobCoder
    def heapifyDown(self, index):
        # while the current node given at index has at least a left child,
        # move the node "down" the tree until the heap is restored
        # (in a complete binary tree, if a node has no left child then it has no left or right children)
        while self.hasLeftChild(index):
            # assume the left child is the largest
            largerChildIndex = self.getLeftChildIndex(index)

            # check if a right child exists and if it is larger than left child
            if self.hasRightChild(index) and self.heap[self.getRightChildIndex(index)] > self.heap[largerChildIndex]:
                # if yes, set largerChildIndex equal to the right child's index
                largerChildIndex = self.getRightChildIndex(index)

            # if the current node is smaller than its largest child, it needs to be swapped
            if self.heap[index] < self.heap[largerChildIndex]:
                # call the previously defined swap function to swap the different indices
                self.swap(index, largerChildIndex)

                # move the index "down" to continue to restore the heap
                index = largerChildIndex

            # else the loop is broken because the current node is larger than both left and right children
            # this is the break condition -- the heap has been restored
            else:
                break


# function to display the current count of UNREAD emails (emails still in the priority queue)
# SOURCE: Myself
def emailCount(heap):
    # print statement to display the number of items in the heap (aka the number of emails left to read)
    # calling size() function defined earlier
    print(f"\nThere are {heap.size()} emails to read.")

# function to display the email contents
# SOURCE: Myself, ChatGPT
def emailDisplay(heap):
    # verify the heap still has emails to read using the peek() function defined earlier
    # store the tuple obtained from peek() in variable named topEmail
    topEmail = heap.peek()

    # if the topEmail exists (is not empty), then display the contents appropriately
    if topEmail is not None:
        # unpack the tuple information into priority, date, and emailDict
        priority, date, emailDict = topEmail

        # print statements to display the contents in an orderly fashion
        print("\nNext email:")
        print(f"\tSender: {emailDict['sender']}\n\tSubject: {emailDict['subject']}\n\tDate: {emailDict['date']}")

    # else, there are no more emails in the priority queue, display the appropriate message to the user
    else:
        print("\nThere are no more emails to read.")


# function to remove an email from the heap
# SOURCE: Myself, ChatGPT
def removeEmail(heap):
    # if the heap size is not equal to 0 (meaning the priority queue is not empty)
    # remove the email from the heap using the pop() function defined earlier
    if heap.size() != 0:
        heap.pop()

    # else the heap size is equal to 0 (priority queue is empty)
    # print an error message to the user
    else:
        print("\nInbox is empty. No emails to remove.")


# function to process the Assignment1_Test_File.txt
# SOURCE: Myself, ChatGPT
def processFile():
    # file name is hardcoded into the program
    fileName = "Assignment1_Test_File.txt"

    # initiate the heap for the priority queue, calling the constructor for the previously defined maxHeap class
    heap = maxHeap()

    # open and read the file using a for loop
    with open(fileName) as testFile:

        # for each line within the testFile, perform the following:
        for line in testFile:

            # ensure leading & trailing whitespace is removed
            line = line.strip()

            # if the line is empty, skip over the line and continue
            if not line:
                continue

            # otherwise, the line is not empty
            # obtain the first word by using the index, splitting using space as the delimiter
            # the firstWord variable determines which operations will be performed
            # (either adding the email to the heap, displaying the count, reading (removing) an email, or
            # displaying the contents of the email)
            firstWord = line.split()[0]

            # if the firstWord is email, perform the following:
            if firstWord == "EMAIL":
                # remove the word EMAIL from the line
                removeFirst = line.replace("EMAIL", "", 1)
                # split the line using commas as delimiter
                emailContents = removeFirst.strip().split(",")

                # emailContents is now a list containing the sender at [0], subject at [1], and date at [2]
                # create a dictionary storing the emailContents, this dictionary will be stored in the heap
                emailDict = {"sender": emailContents[0], "subject": emailContents[1], "date": emailContents[2]}

                # look up the priority value for the email's sender in the priority map dictionary
                # (passing in the sender as the key)
                senderPriority = priorityMap[emailContents[0]]

                # reformat date string from MM-DD-YYYY to YYYYMMDD when inserting into the heap
                # (ensures the priority order is preserved)
                # SOURCE: ChatGPT

                # For example Date A = 11-04-2025 and Date B = 10-07-2025
                # Reformatting Date A to 20251104 and Date B to 20251007 ensures that Date A will be displayed first in
                # the priority queue because it is a larger value than Date B

                # split the date at the "-" symbol, store the variables from the dateReformat list appropriately
                dateReformat = emailContents[2].split("-")
                month = dateReformat[0]
                day = dateReformat[1]
                year = dateReformat[2]

                # combine the year, month, and the day
                newDate = year + month + day

                # push the senderPriority, newDate, and emailDict as a tuple onto the heap
                heap.push((senderPriority, newDate, emailDict))

            # else if the firstWord is "COUNT", call the previously defined emailCount function
            # passing in the heap as a parameter
            elif firstWord == "COUNT":
                emailCount(heap)

            # else if the firstWord is "NEXT", call the previously defined emailDisplay function
            # passing in the heap as a parameter
            elif firstWord == "NEXT":
                emailDisplay(heap)

            # else if the firstWord is "READ", call the previously defined removeEmail function
            # passing in the heap as a parameter
            elif firstWord == "READ":
                removeEmail(heap)

            # else the firstWord is not recognized, print an error message to the user
            else:
                print("ERROR: Command not recognized")


# main method to run the program
# SOURCE: Myself
if __name__ == '__main__':
    # call the previously defined processFile function to run the program
    processFile()



