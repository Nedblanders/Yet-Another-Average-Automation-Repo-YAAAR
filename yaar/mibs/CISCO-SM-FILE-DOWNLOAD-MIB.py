# SNMP MIB module (CISCO-SM-FILE-DOWNLOAD-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-SM-FILE-DOWNLOAD-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 19:03:58 2026
# On host DESKTOP-8D68KPO platform Windows version 11 by user carso
# Using Python version 3.13.7 (tags/v3.13.7:bcee1c3, Aug 14 2025, 14:15:11) [MSC v.1944 64 bit (AMD64)]

if 'mibBuilder' not in globals():
    import sys

    sys.stderr.write(__doc__)
    sys.exit(1)

# Import base ASN.1 objects even if this MIB does not use it

(Integer,
 OctetString,
 ObjectIdentifier) = mibBuilder.importSymbols(
    "ASN1",
    "Integer",
    "OctetString",
    "ObjectIdentifier")

(NamedValues,) = mibBuilder.importSymbols(
    "ASN1-ENUMERATION",
    "NamedValues")
(ConstraintsIntersection,
 ConstraintsUnion,
 SingleValueConstraint,
 ValueRangeConstraint,
 ValueSizeConstraint) = mibBuilder.importSymbols(
    "ASN1-REFINEMENT",
    "ConstraintsIntersection",
    "ConstraintsUnion",
    "SingleValueConstraint",
    "ValueRangeConstraint",
    "ValueSizeConstraint")

# Import SMI symbols from the MIBs this MIB depends on

(ciscoMgmt,) = mibBuilder.importSymbols(
    "CISCO-SMI",
    "ciscoMgmt")

(ModuleCompliance,
 NotificationGroup,
 ObjectGroup) = mibBuilder.importSymbols(
    "SNMPv2-CONF",
    "ModuleCompliance",
    "NotificationGroup",
    "ObjectGroup")

(Bits,
 Counter32,
 Counter64,
 Gauge32,
 Integer32,
 IpAddress,
 ModuleIdentity,
 MibIdentifier,
 NotificationType,
 ObjectIdentity,
 MibScalar,
 MibTable,
 MibTableRow,
 MibTableColumn,
 TimeTicks,
 Unsigned32,
 iso) = mibBuilder.importSymbols(
    "SNMPv2-SMI",
    "Bits",
    "Counter32",
    "Counter64",
    "Gauge32",
    "Integer32",
    "IpAddress",
    "ModuleIdentity",
    "MibIdentifier",
    "NotificationType",
    "ObjectIdentity",
    "MibScalar",
    "MibTable",
    "MibTableRow",
    "MibTableColumn",
    "TimeTicks",
    "Unsigned32",
    "iso")

(DisplayString,
 PhysAddress,
 RowStatus,
 TextualConvention) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "RowStatus",
    "TextualConvention")


# MODULE-IDENTITY

ciscoSmFileDownloadMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 199)
)
if mibBuilder.loadTexts:
    ciscoSmFileDownloadMIB.setRevisions(
        ("2002-05-21 00:00",
         "2001-02-02 00:00")
    )
if mibBuilder.loadTexts:
    ciscoSmFileDownloadMIB.setLastUpdated("200205210000Z")
if mibBuilder.loadTexts:
    ciscoSmFileDownloadMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoSmFileDownloadMIB.setContactInfo("Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-wanatm@cisco.com")
if mibBuilder.loadTexts:
    ciscoSmFileDownloadMIB.setDescription("The MIB module for downloading files to the Service Modules specifically designed for an architecture containing a controller card and a group of sub- ordinate cards or service modules (as in a Switch). These files could contain information for performing any specific operation on the modules. For example, they could contain information on statistics retrieval like, the statistics type, bucket interval etc. The format of these files is implementation dependent.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_CsFileMIBObjects_ObjectIdentity = ObjectIdentity
csFileMIBObjects = _CsFileMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 199, 1)
)
_CsDefineFile_ObjectIdentity = ObjectIdentity
csDefineFile = _CsDefineFile_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 199, 1, 1)
)
_CsDefineFileTable_Object = MibTable
csDefineFileTable = _CsDefineFileTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 199, 1, 1, 1)
)
if mibBuilder.loadTexts:
    csDefineFileTable.setStatus("current")
if mibBuilder.loadTexts:
    csDefineFileTable.setDescription("A table of files that have been downloaded on some non- volatile storage (For example: Hard Disk, Flash Disk etc) on the controller card by mechanisms such as ftp, tftp etc and available for transfer to applicable service modules.")
_CsDefineFileEntry_Object = MibTableRow
csDefineFileEntry = _CsDefineFileEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 199, 1, 1, 1, 1)
)
csDefineFileEntry.setIndexNames(
    (0, "CISCO-SM-FILE-DOWNLOAD-MIB", "csDefineFileIndex"),
)
if mibBuilder.loadTexts:
    csDefineFileEntry.setStatus("current")
if mibBuilder.loadTexts:
    csDefineFileEntry.setDescription("Information for processing the file to be downloaded to service modules. To process a file an application creates an entry in this table. This entry contains information on the file name (csDefineFileName), file operation i.e whether to download contents from the file specified or from contents saved in the database (csDefineFileOperation), slot number of the service module to download to (csDefineSlotNumber), etc. When the entry status (csDefineFileEntryStatus) in this table is 'active', the application uses csDefineFileOperation to perform the necessary operation on the file. csDefineFileStatus contains the overall status of file validation and download. Corresponding entries are created in csFileStatusTable that contains the slot-specific status of the download to service modules. Entries may not be modified or deleted if csDefineFileStatus has a value of 'inProgress'. Further, the entries may not be deleted if csDefineFileEntryStatus is 'active' i.e if the current entry status is 'active', it has to be set to 'notInService' before deletion. Deleting an entry in csDefineFileTable deletes any corresponding entries in csFileStatusTable. Rows may not be created without explicitly setting csDefineFileEntryStatus to either 'createAndGo' or 'createAndWait'.")


class _CsDefineFileIndex_Type(Unsigned32):
    """Custom type csDefineFileIndex based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )


_CsDefineFileIndex_Type.__name__ = "Unsigned32"
_CsDefineFileIndex_Object = MibTableColumn
csDefineFileIndex = _CsDefineFileIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 199, 1, 1, 1, 1, 1),
    _CsDefineFileIndex_Type()
)
csDefineFileIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    csDefineFileIndex.setStatus("current")
if mibBuilder.loadTexts:
    csDefineFileIndex.setDescription("An integer to uniquely identify this entry.")


class _CsDefineFileName_Type(DisplayString):
    """Custom type csDefineFileName based on DisplayString"""
    subtypeSpec = DisplayString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 255),
    )


_CsDefineFileName_Type.__name__ = "DisplayString"
_CsDefineFileName_Object = MibTableColumn
csDefineFileName = _CsDefineFileName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 199, 1, 1, 1, 1, 2),
    _CsDefineFileName_Type()
)
csDefineFileName.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    csDefineFileName.setStatus("current")
if mibBuilder.loadTexts:
    csDefineFileName.setDescription("The name of the file that has been downloaded on some non-volatile storage on the controller card. Explicit device or path names could be prepended to the file name.")


class _CsDefineSlotNumber_Type(Unsigned32):
    """Custom type csDefineSlotNumber based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 32),
        ValueRangeConstraint(100, 100),
    )


_CsDefineSlotNumber_Type.__name__ = "Unsigned32"
_CsDefineSlotNumber_Object = MibTableColumn
csDefineSlotNumber = _CsDefineSlotNumber_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 199, 1, 1, 1, 1, 3),
    _CsDefineSlotNumber_Type()
)
csDefineSlotNumber.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    csDefineSlotNumber.setStatus("current")
if mibBuilder.loadTexts:
    csDefineSlotNumber.setDescription(" An integer that specifies the slot number of the service module to which the file needs to be downloaded. A value of 100 would indicate that file needs to be downloaded to all applicable service modules.")


class _CsDefineFileStatus_Type(Integer32):
    """Custom type csDefineFileStatus based on Integer32"""
    defaultValue = 1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4,
              5,
              6,
              7,
              8,
              9,
              10)
        )
    )
    namedValues = NamedValues(
        *(("inProgress", 1),
          ("success", 2),
          ("noMemory", 3),
          ("fileOpenFailed", 4),
          ("fileReadFailed", 5),
          ("fileNotValid", 6),
          ("downloadFailed", 7),
          ("aborted", 8),
          ("dbUpdateFailed", 9),
          ("miscError", 10))
    )


_CsDefineFileStatus_Type.__name__ = "Integer32"
_CsDefineFileStatus_Object = MibTableColumn
csDefineFileStatus = _CsDefineFileStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 199, 1, 1, 1, 1, 4),
    _CsDefineFileStatus_Type()
)
csDefineFileStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csDefineFileStatus.setStatus("current")
if mibBuilder.loadTexts:
    csDefineFileStatus.setDescription("The overall status of the file validation and service module download as surmised by the controller card. A more detailed status on service module downloads could be obtained in csFileStatusTable which stores download information specific to a particular slot. inProgress - processing file validation/download request success - file has been validated and downloaded to all applicable service modules (as per value in csDefineSlotNumber) successfully. noMemory - failure due to insufficient dynamic memory fileOpenFailed - failure to open the file downloaded to some non-volatile storage on the controller card. fileReadFailed - failure to read the file downloaded to some non-volatile storage on the controller card. fileNotValid - file parsing/validation failed downloadFailed - download to service module failed aborted - download aborted due to switchover in a redundant controller card configuration dbUpdateFailed - error in accessing/updating the database miscError - miscellaneous error due to lack of internal resource (eg. error obtaining semaphore etc) This object is valid only after the entry status becomes 'active'. This object is especially useful when csDefineSlotNumber has a value of 100 signifying a download to all applicable service modules. This object gives overall status of the download request and hence, has a value of 'downloadFailed' even if one SM fails the download. csFileStatusTable could be consulted for the purpose of obtaining a list of SMs that failed the download and their corresponding reasons.")


class _CsDefineFileOperation_Type(Integer32):
    """Custom type csDefineFileOperation based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("sendToSMsOnly", 1),
          ("updateAndSend", 2))
    )


_CsDefineFileOperation_Type.__name__ = "Integer32"
_CsDefineFileOperation_Object = MibTableColumn
csDefineFileOperation = _CsDefineFileOperation_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 199, 1, 1, 1, 1, 5),
    _CsDefineFileOperation_Type()
)
csDefineFileOperation.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    csDefineFileOperation.setStatus("current")
if mibBuilder.loadTexts:
    csDefineFileOperation.setDescription(" An integer that defines the file operation: sendToSMsOnly - send file contents saved in database to all applicable service modules. updateAndSend - validate file, save contents into database and send to all applicable service modules. The database here refers to either a disk or a RAM database that is saved during controller card switchovers. The file contents are saved prior to service module download. In case of failure to download to SMs,the operation could be re-initiated with csDefineFileOperation having value sendToSMsOnly. This would avoid unnecessary download of the same file to controller card storage and file parsing/validation. ")
_CsDefineFileEntryStatus_Type = RowStatus
_CsDefineFileEntryStatus_Object = MibTableColumn
csDefineFileEntryStatus = _CsDefineFileEntryStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 199, 1, 1, 1, 1, 6),
    _CsDefineFileEntryStatus_Type()
)
csDefineFileEntryStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    csDefineFileEntryStatus.setStatus("current")
if mibBuilder.loadTexts:
    csDefineFileEntryStatus.setDescription("The control that allows creation, modification, and deletion of entries. For detailed rules see the DESCRIPTION for csDefineFileEntry.")
_CsFileStatus_ObjectIdentity = ObjectIdentity
csFileStatus = _CsFileStatus_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 199, 1, 2)
)
_CsFileStatusTable_Object = MibTable
csFileStatusTable = _CsFileStatusTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 199, 1, 2, 1)
)
if mibBuilder.loadTexts:
    csFileStatusTable.setStatus("current")
if mibBuilder.loadTexts:
    csFileStatusTable.setDescription("A table containing status of the downloaded file for each applicable service module.")
_CsFileStatusEntry_Object = MibTableRow
csFileStatusEntry = _CsFileStatusEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 199, 1, 2, 1, 1)
)
csFileStatusEntry.setIndexNames(
    (0, "CISCO-SM-FILE-DOWNLOAD-MIB", "csDefineFileIndex"),
    (0, "CISCO-SM-FILE-DOWNLOAD-MIB", "csFileStatusSlotNumber"),
)
if mibBuilder.loadTexts:
    csFileStatusEntry.setStatus("current")
if mibBuilder.loadTexts:
    csFileStatusEntry.setDescription("Status of file download to a particular service module. Entries start to exist in this table only when csDefineFileStatus has been set to 'inProgress'. The number of entries per csFileStatusTable is dependant on csDefineSlotNumber specified. If a valid slot number (between values 1 and 32) is specified then this table would contain only one entry for the slot number specified. If csDefineSlotNumber has value 100, signifying a download to all SMs, an entry exists in csFileStatusTable for each applicable service module on the shelf. Hence, an entry in csDefineFileTable could result in multiple entries in csFileStatusTable. Related entries can be associated due to the common index, csDefineFileIndex, in the tables.")


class _CsFileStatusSlotNumber_Type(Unsigned32):
    """Custom type csFileStatusSlotNumber based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 32),
    )


_CsFileStatusSlotNumber_Type.__name__ = "Unsigned32"
_CsFileStatusSlotNumber_Object = MibTableColumn
csFileStatusSlotNumber = _CsFileStatusSlotNumber_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 199, 1, 2, 1, 1, 1),
    _CsFileStatusSlotNumber_Type()
)
csFileStatusSlotNumber.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    csFileStatusSlotNumber.setStatus("current")
if mibBuilder.loadTexts:
    csFileStatusSlotNumber.setDescription("Slot number that has an applicable service module.")


class _CsFileSlotState_Type(Integer32):
    """Custom type csFileSlotState based on Integer32"""
    defaultValue = 2

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4,
              5,
              6,
              7)
        )
    )
    namedValues = NamedValues(
        *(("inProgress", 1),
          ("notProcessed", 2),
          ("success", 3),
          ("fileOpenFailed", 4),
          ("fileWriteFailed", 5),
          ("aborted", 6),
          ("miscFailure", 7))
    )


_CsFileSlotState_Type.__name__ = "Integer32"
_CsFileSlotState_Object = MibTableColumn
csFileSlotState = _CsFileSlotState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 199, 1, 2, 1, 1, 2),
    _CsFileSlotState_Type()
)
csFileSlotState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csFileSlotState.setStatus("current")
if mibBuilder.loadTexts:
    csFileSlotState.setDescription("The status of the file download to each applicable service module. This status is specific to each slot. inProgress currently downloading file to service module notProcessed not started downloading to service module success successfully downloaded file to service module fileOpenFailed failed to open file on service module fileWriteFailed failed to write file on service module aborted download was terminated (eg. due to switchover in a redundant configuration) miscFailure miscellaneous error during file download")
_CsFileMIBNotificationPrefix_ObjectIdentity = ObjectIdentity
csFileMIBNotificationPrefix = _CsFileMIBNotificationPrefix_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 199, 2)
)
_CsFileMIBNotifications_ObjectIdentity = ObjectIdentity
csFileMIBNotifications = _CsFileMIBNotifications_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 199, 2, 0)
)
_CsFileMIBConformance_ObjectIdentity = ObjectIdentity
csFileMIBConformance = _CsFileMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 199, 3)
)
_CsFileMIBCompliances_ObjectIdentity = ObjectIdentity
csFileMIBCompliances = _CsFileMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 199, 3, 1)
)
_CsFileMIBGroups_ObjectIdentity = ObjectIdentity
csFileMIBGroups = _CsFileMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 199, 3, 2)
)

# Managed Objects groups

csDefineFileGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 199, 3, 2, 1)
)
csDefineFileGroup.setObjects(
      *(("CISCO-SM-FILE-DOWNLOAD-MIB", "csDefineFileName"),
        ("CISCO-SM-FILE-DOWNLOAD-MIB", "csDefineSlotNumber"),
        ("CISCO-SM-FILE-DOWNLOAD-MIB", "csDefineFileStatus"),
        ("CISCO-SM-FILE-DOWNLOAD-MIB", "csDefineFileOperation"),
        ("CISCO-SM-FILE-DOWNLOAD-MIB", "csDefineFileEntryStatus"))
)
if mibBuilder.loadTexts:
    csDefineFileGroup.setStatus("current")
if mibBuilder.loadTexts:
    csDefineFileGroup.setDescription("File download management.")

csFileStatusGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 199, 3, 2, 2)
)
csFileStatusGroup.setObjects(
    ("CISCO-SM-FILE-DOWNLOAD-MIB", "csFileSlotState")
)
if mibBuilder.loadTexts:
    csFileStatusGroup.setStatus("current")
if mibBuilder.loadTexts:
    csFileStatusGroup.setDescription("File status management for applicable service modules.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

csFileMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 199, 3, 1, 1)
)
csFileMIBCompliance.setObjects(
      *(("CISCO-SM-FILE-DOWNLOAD-MIB", "csDefineFileGroup"),
        ("CISCO-SM-FILE-DOWNLOAD-MIB", "csFileStatusGroup"))
)
if mibBuilder.loadTexts:
    csFileMIBCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    csFileMIBCompliance.setDescription("The compliance statement for entities that implement file downloads.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-SM-FILE-DOWNLOAD-MIB",
    **{"ciscoSmFileDownloadMIB": ciscoSmFileDownloadMIB,
       "csFileMIBObjects": csFileMIBObjects,
       "csDefineFile": csDefineFile,
       "csDefineFileTable": csDefineFileTable,
       "csDefineFileEntry": csDefineFileEntry,
       "csDefineFileIndex": csDefineFileIndex,
       "csDefineFileName": csDefineFileName,
       "csDefineSlotNumber": csDefineSlotNumber,
       "csDefineFileStatus": csDefineFileStatus,
       "csDefineFileOperation": csDefineFileOperation,
       "csDefineFileEntryStatus": csDefineFileEntryStatus,
       "csFileStatus": csFileStatus,
       "csFileStatusTable": csFileStatusTable,
       "csFileStatusEntry": csFileStatusEntry,
       "csFileStatusSlotNumber": csFileStatusSlotNumber,
       "csFileSlotState": csFileSlotState,
       "csFileMIBNotificationPrefix": csFileMIBNotificationPrefix,
       "csFileMIBNotifications": csFileMIBNotifications,
       "csFileMIBConformance": csFileMIBConformance,
       "csFileMIBCompliances": csFileMIBCompliances,
       "csFileMIBCompliance": csFileMIBCompliance,
       "csFileMIBGroups": csFileMIBGroups,
       "csDefineFileGroup": csDefineFileGroup,
       "csFileStatusGroup": csFileStatusGroup}
)
