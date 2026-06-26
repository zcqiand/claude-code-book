@Entity
@Table(name = "notification_dispatch",
       uniqueConstraints = @UniqueConstraint(columnNames = {"event_id", "recipient_id", "channel"}))
public class NotificationDispatch {
    @Id @GeneratedValue private Long id;
    private String eventId;                  -- UUID 唯一标识事件
    private Long recipientId;
    private String channel;                  -- "email" | "dingtalk" | "slack"
    private Instant sentAt;
}