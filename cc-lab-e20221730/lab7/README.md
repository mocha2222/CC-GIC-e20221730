# Cloud Lab 7 Submission — API Gateway and DynamoDB

Copy this template to `cc-lab-YOUR_ID/lab7/README.md` in your own repository. Follow [the instructions](lab7-instruction.md). Put your screenshots in `lab7/images/` and your three scripts in `lab7/`.

- **Student name: Soeng Prakbormey**
- **Student ID: e20221730**
- **Learner Lab user name: SOENG_PRAKBORMEY**
- **Date completed: 23/12/2026**

---

## 1. DynamoDB table

![Fruits table](images/01-dynamodb-table.png)

## 2. Table items

![Items in the Fruits table](images/02-dynamodb-items.png)

## 3. REST API resources

![API resources and methods](images/03-api-resources.png)

## 4. GET mapping template

![GET mapping template](images/04-get-mapping-template.png)

## 5. POST /fruit

![POST request](images/05-post-request.png)

## 6. GET /fruit/{name}

![GET request](images/06-get-request.png)

## 7. Stage and Invoke URL

![Stage v1](images/07-stage.png)

## Scripts

- [populate_table.py](populate_table.py)
- [get_fruit.py](get_fruit.py)
- [add_fruit.py](add_fruit.py)

---

## Questions

1. `Apple / Red` and `Apple / Green` are two separate items. Why does DynamoDB accept two items with the same `Name`?

   **Answer:** The `Fruits` table uses a composite primary key made up of `Name` (partition key) and `Color` (sort key). The two apples have different colors, so each has a unique key even though they share the same name.

2. Your API's `GET` method sends a `POST` request to DynamoDB. Explain why.

   **Answer:** The client uses `GET` to read a fruit. DynamoDB uses HTTP `POST` for its API operations, including `GetItem`. API Gateway translates the client's request into a `POST` request with the table name and primary key in the JSON body.

3. What does a mapping template do? Use your GET template as the example: where does each value come from?

   **Answer:** A mapping template converts the incoming request into the JSON format DynamoDB expects. For `GET /fruit/Apple?color=Red`, the template builds the request as follows.

   - `TableName` is fixed in the template as `Fruits`.
   - `$input.params('name')` reads `Apple` from the URL path and uses it for `Name`.
   - `$input.params('color')` reads `Red` from the query string and uses it for `Color`.
   - `S` tells DynamoDB that both key values are strings.

4. What happened when you called `GET /fruit/Apple` **without** the `color` parameter? Why?

   **Answer:** Without `color`, the request cannot retrieve either apple because `GetItem` requires both parts of the primary key. Adding `?color=Red` supplies the missing sort key and returns the red apple with the flavor `Sweet`, as shown in section 6.

5. This API has no server and no Lambda function. Name one advantage and one limit of integrating API Gateway directly with DynamoDB.

   - **Advantage:** Direct integration avoids Lambda invocation costs and leaves less code to maintain.
   - **Limitation:** Each integration calls one DynamoDB operation. A workflow that reads an item, applies custom rules, and then updates it needs additional logic elsewhere.

## Problems and how I solved them (optional)

## AI note (optional)

One suggestion an AI tool gave you and how you checked it.

## Clean up

- [ ] `FruitsAPI` deleted.
- [ ] `Fruits` table deleted.
