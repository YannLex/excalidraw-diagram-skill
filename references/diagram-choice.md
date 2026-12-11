# Choose a diagram for the user's question

This is a selection guide, not a fixed style template. Use the user's intended question, audience, and existing drawing to choose the smallest useful view. An explicit requested diagram type, example, or established canvas style takes precedence. Do not turn every task into a flowchart or teaching knowledge graph.

## Selection procedure

1. Identify what the reader must understand or decide: steps, timing, data movement, structure, behavior, interface layout, comparison, planning, or learning.
2. Choose one primary diagram from the table. Use a second linked view only if it answers a genuinely different question. A system's static structure and a request's runtime order usually belong in separate architecture and sequence views.
3. Briefly state the choice and why, in the user's language, then create the requested editable drawing. For example: “采用时序图，重点展示各服务的调用先后与重试。” The choice explanation must not replace the drawing.
4. If the available information supports a reasonable first draft, proceed and label material assumptions. Ask only when a missing fact would change the diagram's meaning. Do not invent dates, durations, measurements, participants, customer research, or business facts to fill a template.
5. Preserve the selected notation. Check the particular semantics below before the existing skill's geometry, rendering, and delivery checks.

## Primary diagram and visual grammar

| What the user wants to explain | Choose | Visual grammar and checks |
| --- | --- | --- |
| Steps, branching, success/failure paths, diagnostic decisions | Flowchart | Ordered actions; decision nodes carry actual conditions; exits are labelled. Do not add lifelines just because multiple services are named. |
| Steps plus responsibility or handoffs across roles/teams | Swimlane flowchart | Group steps in labelled lanes for owners. Preserve process order across lane boundaries. |
| Who calls whom, in what order; requests, callbacks, async messages, retries | Sequence diagram | Participants across the top, lifelines downward, messages in chronological order. Make retry/alternative branches and async intent explicit. A generic arrow chain loses the timing dimension. |
| Where information originates, is transformed/stored, and goes next | Data-flow diagram | External actors, processes, data stores, and directed flows labelled with the data. Focus on movement/transformation, not control decisions or a fabricated timeline. |
| Services, modules, deployment zones, dependencies, trust/system boundaries | Architecture/component/deployment view | Use consistent abstraction level and meaningful boundaries. Label connections with their role; separate deployment details from logical components when needed. |
| States, events, lifecycle transitions | UML state diagram | Show states and event/condition-labelled transitions. States are not a list of implementation tasks. |
| Object/domain structure, ownership and relationships | UML class diagram; ER when the question is data modelling | Use class/entity structure and relationships; show cardinality when known. Do not invent database fields or cardinalities. |
| One broad topic, brainstorming, study outline | Mind map | Central topic with branches; use a hierarchy/tree for decomposition. A bubble map describes attributes, double bubble compares two topics, and multi-flow places causes and effects around an event. |
| Several concepts and their semantic relationships; teaching a mechanism | Concept/knowledge map | Label relations, expose the key mechanism, and use the existing teaching mode. A mind map's plain branches do not express arbitrary semantic relationships. |
| Task duration, overlap, deadlines, dependencies | Gantt chart | Tasks on one axis, time on the other, interval bars and milestones. Use supplied dates/durations; with only ordering information use a phase roadmap instead. |
| Screen/page structure, content hierarchy, navigation and controls | Wireframe | Spatial page/screen frames and recognisable controls, usually low fidelity. Uniform panels and repeated buttons are appropriate; do not replace them with concept nodes and mandatory arrows. |
| Validate a new business or product idea | Lean Canvas | One page with nine labelled areas: problem, solution, unique value proposition, unfair advantage, customer segments, key metrics, channels, cost structure, revenue streams. Keep unknowns explicit. |
| Strengths, weaknesses, opportunities and threats | SWOT matrix | Four clearly labelled quadrants, separating internal strengths/weaknesses from external opportunities/threats. An empty or uncertain quadrant is preferable to fabricated claims. |
| Competitors or alternatives against shared criteria | Comparison matrix / positioning map | Use common criteria; use a two-axis position map only when both axes have defined meanings and evidence. For two topics' shared/distinct traits a double bubble can be clearer. |
| Target users, goals, needs, constraints and frustrations | Persona cards | Distinct personae with goal/context/friction sections. Mark assumptions; do not present fictional research as observed data. |
| Many raw ideas that need grouping | Visual brainstorming / affinity clusters | Group related ideas, label clusters, leave room for movement. Use connections only where a specific relationship helps. |
| Present an argument to an audience | Presentation frames / storyboard | Order frames around the audience's questions. Choose the right diagram inside each frame instead of forcing one giant graph. |

## The remaining use cases are contexts, not single diagram types

- **Education:** a concept map for relationships, a flowchart for a procedure, a timeline for history, or a comparison for distinctions. Use teaching mode when teaching is the goal.
- **Job interviews and hiring:** architecture for a system-design overview, sequence for a key interaction, or flowchart for an algorithm. Prefer the view that answers the actual interview question.
- **Game design:** choose mechanics/state diagrams, progression flows, maps, or wireframes according to the task.
- **Virtual tabletop:** choose spatial maps, encounter/branching flows, character sheets, or campaign relationship maps. Spatial distance, regions, and legends can carry meaning without arrows.
- **Mermaid diagrams:** Mermaid is an optional authoring route, not a separate communication goal. Select flowchart/sequence/state/class/ER grammar first. Use Mermaid only when requested or suitable, and deliver editable Excalidraw elements when that is the target.

The examples above are achievable with ordinary Excalidraw elements. Using Excalidraw Plus use cases as references does not require a Plus subscription or its AI service.

## Avoid choosing by keywords alone

- “订单系统有哪些服务以及如何依赖？” → architecture.
- “订单请求从前端到支付服务的调用先后、回调和重试？” → sequence.
- “订单数据从采集、处理到数仓的流向？” → data flow.
- “订单退款怎么审批，谁负责每一步？” → swimlane.
- “订单从待付款到完成、取消的事件？” → state.
- “订单管理页面上有哪些区域和按钮？” → wireframe.

## Sources

The selection procedure and decision rules are this skill's synthesis, not a claim that the vendor prescribes one mandatory format. Official examples and terminology:

- [Excalidraw use cases](https://plus.excalidraw.com/use-cases)
- [Flowcharts, including swimlanes and decisions](https://plus.excalidraw.com/use-cases/flowchart)
- [Sequence diagrams](https://plus.excalidraw.com/use-cases/sequence-diagram)
- [Data-flow diagrams vs flowcharts](https://plus.excalidraw.com/use-cases/data-flow-diagram)
- [Software architecture](https://plus.excalidraw.com/use-cases/software-architecture-diagram)
- [UML diagrams](https://plus.excalidraw.com/use-cases/uml-diagram)
- [Mind maps and concept maps](https://plus.excalidraw.com/use-cases/mind-map)
- [Gantt charts](https://plus.excalidraw.com/use-cases/gantt-chart)
- [Wireframes](https://plus.excalidraw.com/use-cases/wireframe)
- [Lean Canvas](https://plus.excalidraw.com/use-cases/lean-canvas)
- [SWOT](https://plus.excalidraw.com/use-cases/swot-analysis)
- [Competitor analysis](https://plus.excalidraw.com/use-cases/competitor-analysis)
- [User personas](https://plus.excalidraw.com/use-cases/user-personas)
