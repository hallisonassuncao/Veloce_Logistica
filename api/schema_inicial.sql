-- modelo inicial de banco de dados (postgresql) - veloce logistica inteligente

create table veiculos (
    id serial primary key,
    placa varchar(10) unique not null,
    modelo varchar(100) not null,
    ano int not null,
    quilometragem_atual numeric(12, 2) default 0.0,
    status varchar(30) default 'ATIVO',
    criado_em timestamp default current_timestamp
);

create table motoristas (
    id serial primary key,
    nome varchar(150) not null,
    cnh varchar(20) unique not null,
    telefone_whatsapp varchar(20) not null,
    ativo boolean default true
);

create table telemetria (
    id serial primary key,
    veiculo_id int references veiculos(id) on delete cascade,
    temperatura_motor numeric(5, 2),
    consumo_medio numeric(6, 2),
    codigo_erro_obd varchar(20),
    quilometragem_registro numeric(12, 2),
    registrado_em timestamp default current_timestamp
);

create table predicoes_manutencao (
    id serial primary key,
    veiculo_id int references veiculos(id) on delete cascade,
    telemetria_id int references telemetria(id),
    componente_risco varchar(100) not null,
    probabilidade_falha numeric(5, 2) not null,
    prioridade varchar(20) not null,
    prazo_estimado_dias int,
    payload_resposta jsonb,
    processado_em timestamp default current_timestamp
);

create table ordens_servico (
    id serial primary key,
    veiculo_id int references veiculos(id) on delete cascade,
    predicao_id int references predicoes_manutencao(id),
    descricao text not null,
    prioridade varchar(20) not null,
    status varchar(30) default 'ABERTA',
    notificado_whatsapp boolean default false,
    criado_em timestamp default current_timestamp
);
