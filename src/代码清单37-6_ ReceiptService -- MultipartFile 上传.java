@Service
@RequiredArgsConstructor
public class ReceiptService {

    private final ReceiptRepository receiptRepo;
    private final OcrClient ocrClient;

    @Value("${receipt.storage-root:./uploads}")
    private String storageRoot;

    private static final Set<String> ALLOWED_MIME = Set.of(
        "image/jpeg", "image/png", "image/webp", "application/pdf"
    );
    private static final long MAX_SIZE = 10 * 1024 * 1024L;     -- 10MB

    @Transactional
    public Receipt upload(Long reportId, MultipartFile file) {
        validate(file);

        String ext = getExtension(file.getOriginalFilename());
        String storedName = UUID.randomUUID().toString().replace("-", "") + ext;
        Path dest = Paths.get(storageRoot, String.valueOf(reportId), storedName);
        try {
            Files.createDirectories(dest.getParent());
            file.transferTo(dest);
        } catch (IOException e) {
            throw new OcrException("文件保存失败", e);
        }

        OcrResult ocr = ocrClient.extractReceipt(dest.toFile());

        Receipt receipt = Receipt.builder()
            .reportId(reportId)
            .filePath(dest.toString())
            .originalName(file.getOriginalFilename())
            .fileSize(file.getSize())
            .mimeType(file.getContentType())
            .ocrResult(ocr.toString())
            .uploadedAt(Instant.now())
            .build();
        return receiptRepo.save(receipt);
    }

    private void validate(MultipartFile file) {
        if (file.isEmpty()) throw new ValidationException("文件不能为空");
        if (file.getSize() > MAX_SIZE) throw new ValidationException("文件超过 10MB");
        if (!ALLOWED_MIME.contains(file.getContentType()))
            throw new ValidationException("不支持的文件类型: " + file.getContentType());
    }
}