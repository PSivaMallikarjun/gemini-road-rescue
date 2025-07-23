view: claim_insights {
  sql_table_name: `your_project.your_dataset.claim_events` ;;

  dimension: claim_id {
    type: string
    sql: ${TABLE}.claim_id ;;
  }
  dimension: claim_type {
    type: string
    sql: ${TABLE}.type ;;
  }
  dimension: status {
    type: string
    sql: ${TABLE}.status ;;
  }
  dimension: timestamp {
    type: time
    sql: ${TABLE}.timestamp ;;
  }

  measure: total_claims {
    type: count
    sql: ${TABLE}.claim_id ;;
  }
  measure: successful_routes {
    type: count
    filters: [status: "routed"]
  }
  measure: failed_routes {
    type: count
    filters: [status: "error"]
  }
}
