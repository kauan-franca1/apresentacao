package br.com.neosolar.evento;

import com.sankhya.extensions.eventoprogramavel.EventoProgramavelJava;
import com.sankhya.jape.vo.DynamicVO;
import com.sankhya.jape.event.EntityEvent;

/**
 * Evento Programável Java: preenchimento automático dos campos
 * "Finalidade da Operação" (FINOPER) e "Natureza" (NATUREZA) no
 * cabeçalho da tela Central de Compras, a depender do valor de
 * "Tipo Operação" (TIPOPER).
 *
 * AJUSTAR:
 * - Nomes reais dos campos (TIPOPER, FINOPER, NATUREZA) conforme o
 *   dicionário de dados da entidade usada pela Central de Compras.
 * - Cadastrar esta classe como Evento Programável Java na entidade
 *   correta pelo Configurador.
 *
 * Não cobre: cabeçalho abrir em branco por padrão (isso é config de
 * tela / valor padrão de campo, não evento de persistência).
 */
public class CentralComprasCabecalhoEvento implements EventoProgramavelJava {

    private static final int TIPOPER_2000 = 2000;
    private static final int TIPOPER_2001 = 2001;
    private static final int TIPOPER_2020 = 2020;

    @Override
    public void beforeInsert(EntityEvent event) throws Exception {
        aplicarRegras(event);
    }

    @Override
    public void beforeUpdate(EntityEvent event) throws Exception {
        aplicarRegras(event);
    }

    private void aplicarRegras(EntityEvent event) throws Exception {
        DynamicVO registro = (DynamicVO) event.getVo();

        Integer tipoOperacao = registro.asInt("TIPOPER");
        if (tipoOperacao == null) {
            return;
        }

        switch (tipoOperacao) {
            case TIPOPER_2000:
                registro.setProperty("FINOPER", 13);
                registro.setProperty("NATUREZA", "3010100");
                break;
            case TIPOPER_2001:
                registro.setProperty("FINOPER", 33);
                registro.setProperty("NATUREZA", "3010200");
                break;
            case TIPOPER_2020:
                registro.setProperty("FINOPER", 14);
                registro.setProperty("NATUREZA", "0");
                break;
            default:
                break;
        }
    }

    @Override
    public void afterInsert(EntityEvent event) throws Exception {
    }

    @Override
    public void afterUpdate(EntityEvent event) throws Exception {
    }

    @Override
    public void beforeDelete(EntityEvent event) throws Exception {
    }

    @Override
    public void afterDelete(EntityEvent event) throws Exception {
    }
}
