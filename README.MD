O primeiro algoritmo (somaSequencial) é consistentemente mais rápido pois ele apenas passa pela lista uma vez e acumula valores enquanto o segundo (somaDivisao) cria novas listas (lista[:meio]) e copia os elementos da lista original para as novas criadas.

COmplexidade de tempo da somaSequencial:
T(n)=n⋅O(1)=O(n)
Explicação: o algoritmo faz uma operação constante de ler, somar e atribuir um valor consecutivamente enquanto avança pela lista, o esforço da ação individual de cada elemento é O(1). Ao multiplicar o esforço individual pela quantidade de elementos da lista (n) a complexidade de tempo se torna O(n)

 A complexidade é linear e proporcional ao tamanho da lista

Complexidade de espaço da somaSequencial
S(n)=O(1)
Explicação: o algoritmo usa apenas a variavel soma e a variavel x (loop), ou seja o uso da memória não é afetado pelo tamanho da lista, portanto a complexidade de espaço é O(1)

A complexidade é constante

Complexidade de tempo da somaDivisao:
T(n)=O(n log n)
Explicação: O algoritmo divide a lista em duas partes repetidamente (como uma árvore binária). A cada divisão ele cria duas novas listas usando slicing: lst[:meio] e lst[meio:]
Criar essas sublistas custa O(n), porque é necessário copiar os elementos.
Como a divisão continua até listas de tamanho 1, formam-se cerca de log n níveis de recursão.
Então o trabalho total é:
O(n) para copiar os elementos em cada nível
log n níveis de divisão

T(n)=O(n)⋅O(log n)=O(n log n)
A complexidade é quase-linear, e cresce mais rápido que a soma sequencial por causa da recursão e da criação de sublistas.

Complexidade de espaço da somaDivisão:
S(n)=O(n)
Em cada chamada recursiva o algoritmo cria duas novas listas com partes da original. Apesar de essas listas diminuírem de tamanho conforme a recursão aprofunda, a soma do espaço total de todas as sublistas criadas é proporcional a n.
Além disso, a recursão utiliza memória extra na pilha de chamadas, o que adiciona mais espaço proporcional à profundidade (log n), mas isso é pequeno comparado ao custo dos slices.
Portanto, o espaço total usado cresce proporcionalmente ao tamanho da lista.

A complexidade é linear.