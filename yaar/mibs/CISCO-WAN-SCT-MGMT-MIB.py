# SNMP MIB module (CISCO-WAN-SCT-MGMT-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-WAN-SCT-MGMT-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 19:20:34 2026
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

(SnmpAdminString,) = mibBuilder.importSymbols(
    "SNMP-FRAMEWORK-MIB",
    "SnmpAdminString")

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

ciscoWanSctMgmtMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 236)
)
if mibBuilder.loadTexts:
    ciscoWanSctMgmtMIB.setRevisions(
        ("2002-05-21 00:00",
         "2001-11-18 00:00",
         "2001-09-17 00:00")
    )
if mibBuilder.loadTexts:
    ciscoWanSctMgmtMIB.setLastUpdated("200205210000Z")
if mibBuilder.loadTexts:
    ciscoWanSctMgmtMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoWanSctMgmtMIB.setContactInfo(" Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-wanatm@cisco.com")
if mibBuilder.loadTexts:
    ciscoWanSctMgmtMIB.setDescription("MIB module to manage SCT files in a node. SCTs (Service Class Templates) are nodal configuration files, which define the traffic characteristics of a switch based on class of service queues. There is a unique SCT file for every combination of card type, SCT type, SCT Id and major SCT version. For instance, the file AXSM_PORT_SCT.4.V2 refers to a SCT for the card type AXSM, port type SCT, SCT id 4 and a major version of 2. SCTs are transfered to a node using FTP by NMS. The NMS adds, deletes, discovers and monitors SCT files in a node using this MIB.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_CiscoWanSctMgmtMIBObjects_ObjectIdentity = ObjectIdentity
ciscoWanSctMgmtMIBObjects = _CiscoWanSctMgmtMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 236, 1)
)
_CwSctFileMgmtTable_Object = MibTable
cwSctFileMgmtTable = _CwSctFileMgmtTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 236, 1, 1)
)
if mibBuilder.loadTexts:
    cwSctFileMgmtTable.setStatus("current")
if mibBuilder.loadTexts:
    cwSctFileMgmtTable.setDescription("This MIB defines a SCT file management table in which each row corresponds to a unique SCT file. When the NMS needs to add a SCT to a node, it transfers the SCT file to a transient storage area on the node. The NMS then performs a SET operation requesting the agent to accept the transferred file. The agent validates the integrity of the file and if valid, transfers the file to a secure area. It would then create a new row in the SCT file management table. This newly added row is then advertised to all NMS in the network using appropriate traps (refer CISCO-WAN-SCT-MGMT-TRAPS-MIB). Once a row is created, the agent keeps track of the operational status of the corresponding SCT file. The NMS can query the status of a SCT file by performing a GET operation on the row. The NMS can delete a SCT file and its corresponding row in the SCT file management table by performing a SET operation with the appropriate RowStatus. The agent, upon successful deletion of the row would advertise this configuration change to all the NMS using appropriate traps. The NMS could also perform a GETNEXT operation to discover all the configured SCTs on a node.")
_CwSctFileMgmtEntry_Object = MibTableRow
cwSctFileMgmtEntry = _CwSctFileMgmtEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 236, 1, 1, 1)
)
cwSctFileMgmtEntry.setIndexNames(
    (0, "CISCO-WAN-SCT-MGMT-MIB", "cwSctCardType"),
    (0, "CISCO-WAN-SCT-MGMT-MIB", "cwSctType"),
    (0, "CISCO-WAN-SCT-MGMT-MIB", "cwSctId"),
    (0, "CISCO-WAN-SCT-MGMT-MIB", "cwSctMajorVersion"),
)
if mibBuilder.loadTexts:
    cwSctFileMgmtEntry.setStatus("current")
if mibBuilder.loadTexts:
    cwSctFileMgmtEntry.setDescription("An entry in the SCT file Management Table. This represents a unique SCT file in the node. Each entry contains the configuration and status information of a specific SCT in the node.")


class _CwSctCardType_Type(Integer32):
    """Custom type cwSctCardType based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4,
              5)
        )
    )
    namedValues = NamedValues(
        *(("axsm", 1),
          ("axsme", 2),
          ("pxm1e", 3),
          ("hsfr", 4),
          ("axsmxg", 5))
    )


_CwSctCardType_Type.__name__ = "Integer32"
_CwSctCardType_Object = MibTableColumn
cwSctCardType = _CwSctCardType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 236, 1, 1, 1, 1),
    _CwSctCardType_Type()
)
cwSctCardType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cwSctCardType.setStatus("current")
if mibBuilder.loadTexts:
    cwSctCardType.setDescription("This represents service modules in a node that require the use of a SCT. The content of the SCT varies depending on the specific hardware used. Hence there is a different SCT for every type of card. The card types that support SCTs are listed in the SYNTAX clause")


class _CwSctType_Type(Integer32):
    """Custom type cwSctType based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("portSct", 1),
          ("cardSct", 2))
    )


_CwSctType_Type.__name__ = "Integer32"
_CwSctType_Object = MibTableColumn
cwSctType = _CwSctType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 236, 1, 1, 1, 2),
    _CwSctType_Type()
)
cwSctType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cwSctType.setStatus("current")
if mibBuilder.loadTexts:
    cwSctType.setDescription("There are several types of SCTs. The portSct (1) specifies traffic parameters that are applicable to a logical port within a card. The cardSct (2) specifies traffic parameters that are applicable to the whole card.")


class _CwSctId_Type(Unsigned32):
    """Custom type cwSctId based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65535),
    )


_CwSctId_Type.__name__ = "Unsigned32"
_CwSctId_Object = MibTableColumn
cwSctId = _CwSctId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 236, 1, 1, 1, 3),
    _CwSctId_Type()
)
cwSctId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cwSctId.setStatus("current")
if mibBuilder.loadTexts:
    cwSctId.setDescription("Each logical port on a service module could need different 'class of service' characteristics. This can be achieved by applying different SCTs on different ports. Thus for a given card type, there could be multiple SCTs of different IDs.")


class _CwSctMajorVersion_Type(Unsigned32):
    """Custom type cwSctMajorVersion based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65535),
    )


_CwSctMajorVersion_Type.__name__ = "Unsigned32"
_CwSctMajorVersion_Object = MibTableColumn
cwSctMajorVersion = _CwSctMajorVersion_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 236, 1, 1, 1, 4),
    _CwSctMajorVersion_Type()
)
cwSctMajorVersion.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cwSctMajorVersion.setStatus("current")
if mibBuilder.loadTexts:
    cwSctMajorVersion.setDescription("The SCT file consists of several tables. The number of tables depend on the service module card type. Both the contents and the row/column size of a table are subject to change. The major version is incremented by the manager whenever there is a change in the row/column size of the table.")


class _CwSctFileName_Type(SnmpAdminString):
    """Custom type cwSctFileName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 132),
    )


_CwSctFileName_Type.__name__ = "SnmpAdminString"
_CwSctFileName_Object = MibTableColumn
cwSctFileName = _CwSctFileName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 236, 1, 1, 1, 5),
    _CwSctFileName_Type()
)
cwSctFileName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwSctFileName.setStatus("current")
if mibBuilder.loadTexts:
    cwSctFileName.setDescription("This object specifies the absolute path name of the file corresponding to the SCT indices. After the agent accepts a SET operation and creates a new row in the SCT file management table, it transfers the file from the transient storage area to a secure location on the disk. This object identifies the absolute path name of the secure location on disk. The file name would be in the format: <CardType>_SCT.<SCTType>.<SCTId>.V<Major version> ")


class _CwSctFileMinorVersion_Type(Unsigned32):
    """Custom type cwSctFileMinorVersion based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_CwSctFileMinorVersion_Type.__name__ = "Unsigned32"
_CwSctFileMinorVersion_Object = MibTableColumn
cwSctFileMinorVersion = _CwSctFileMinorVersion_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 236, 1, 1, 1, 6),
    _CwSctFileMinorVersion_Type()
)
cwSctFileMinorVersion.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwSctFileMinorVersion.setStatus("current")
if mibBuilder.loadTexts:
    cwSctFileMinorVersion.setDescription("The SCT file consists of several tables. The number of tables depend on the service module card type. Both the contents and the row/column size of a table are subject to change. The minor version is incremented by the manager whenever there is a change in contents of the table.")
_CwSctFileChecksum_Type = Unsigned32
_CwSctFileChecksum_Object = MibTableColumn
cwSctFileChecksum = _CwSctFileChecksum_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 236, 1, 1, 1, 7),
    _CwSctFileChecksum_Type()
)
cwSctFileChecksum.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cwSctFileChecksum.setStatus("current")
if mibBuilder.loadTexts:
    cwSctFileChecksum.setDescription("The manager specifies this checksum when trying to add a SCT on the node. The agent while acting on the SET operation would perform a checksum computation on the FTPed file and compare against this object. If they differ, the SET operation would be negated. If same, the file is considered valid and this value is stored in a persistent database. SCT files across the network with the same combination of card type, sct type, major and minor versions would have the same checksum.")


class _CwSctFileDescription_Type(SnmpAdminString):
    """Custom type cwSctFileDescription based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 132),
    )


_CwSctFileDescription_Type.__name__ = "SnmpAdminString"
_CwSctFileDescription_Object = MibTableColumn
cwSctFileDescription = _CwSctFileDescription_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 236, 1, 1, 1, 8),
    _CwSctFileDescription_Type()
)
cwSctFileDescription.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cwSctFileDescription.setStatus("current")
if mibBuilder.loadTexts:
    cwSctFileDescription.setDescription("A description string can be associated with a specific SCT index and in turn the SCT file. This may be used for associating customized filenames.")


class _CwSctFileOperStatus_Type(Integer32):
    """Custom type cwSctFileOperStatus based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("valid", 1),
          ("invalid", 2),
          ("absent", 3))
    )


_CwSctFileOperStatus_Type.__name__ = "Integer32"
_CwSctFileOperStatus_Object = MibTableColumn
cwSctFileOperStatus = _CwSctFileOperStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 236, 1, 1, 1, 9),
    _CwSctFileOperStatus_Type()
)
cwSctFileOperStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwSctFileOperStatus.setStatus("current")
if mibBuilder.loadTexts:
    cwSctFileOperStatus.setDescription("Reflects the operational status of the SCT file. The agent sets the value to valid(1) if the computed checksum of the SCT file matches the provisioned checksum. The agent sets the value to invalid(2) if the computed checksum of the SCT file mismatches with the provisioned checksum. This usually suggests a corrupted SCT file. The agent sets the value to absent(3) if the file is missing in the secure area of the disk, while a row exists in the SCT file management table.")
_CwSctFileRowStatus_Type = RowStatus
_CwSctFileRowStatus_Object = MibTableColumn
cwSctFileRowStatus = _CwSctFileRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 236, 1, 1, 1, 10),
    _CwSctFileRowStatus_Type()
)
cwSctFileRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cwSctFileRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cwSctFileRowStatus.setDescription(" * To create a row, the manager needs to perform a SET operations with a 'CreateAndGo' option. The agent would validate the file specified by the indices if found valid would create a new row. * SET operation with 'CreateAndWait' option will be rejected by the agent. * SET operations with 'active' option would be treated as a modify operation. The only objects that can be modified in a row are the cwSctFileDescription and the cwSctFileMinorVersion. * SET operation with a 'Destroy' option would be used for deleting a row in the cwSctFileMgmtTable and its associated SCT file in the switch. * The GET status of this object would always return 'active'. ")
_CiscoWanSctMgmtMIBConformance_ObjectIdentity = ObjectIdentity
ciscoWanSctMgmtMIBConformance = _CiscoWanSctMgmtMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 236, 3)
)
_CiscoWanSctMgmtMIBCompliances_ObjectIdentity = ObjectIdentity
ciscoWanSctMgmtMIBCompliances = _CiscoWanSctMgmtMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 236, 3, 1)
)
_CiscoWanSctMgmtMIBGroups_ObjectIdentity = ObjectIdentity
ciscoWanSctMgmtMIBGroups = _CiscoWanSctMgmtMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 236, 3, 2)
)

# Managed Objects groups

cwSctFileMgmtObjectGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 236, 3, 2, 1)
)
cwSctFileMgmtObjectGroup.setObjects(
      *(("CISCO-WAN-SCT-MGMT-MIB", "cwSctFileName"),
        ("CISCO-WAN-SCT-MGMT-MIB", "cwSctFileMinorVersion"),
        ("CISCO-WAN-SCT-MGMT-MIB", "cwSctFileChecksum"),
        ("CISCO-WAN-SCT-MGMT-MIB", "cwSctFileDescription"),
        ("CISCO-WAN-SCT-MGMT-MIB", "cwSctFileOperStatus"),
        ("CISCO-WAN-SCT-MGMT-MIB", "cwSctFileRowStatus"))
)
if mibBuilder.loadTexts:
    cwSctFileMgmtObjectGroup.setStatus("current")
if mibBuilder.loadTexts:
    cwSctFileMgmtObjectGroup.setDescription("Objects used for SCT file management.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

cwSctFileMgmtMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 236, 3, 1, 1)
)
cwSctFileMgmtMIBCompliance.setObjects(
    ("CISCO-WAN-SCT-MGMT-MIB", "cwSctFileMgmtObjectGroup")
)
if mibBuilder.loadTexts:
    cwSctFileMgmtMIBCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cwSctFileMgmtMIBCompliance.setDescription("The compliance statement for Cisco SCT file management group.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-WAN-SCT-MGMT-MIB",
    **{"ciscoWanSctMgmtMIB": ciscoWanSctMgmtMIB,
       "ciscoWanSctMgmtMIBObjects": ciscoWanSctMgmtMIBObjects,
       "cwSctFileMgmtTable": cwSctFileMgmtTable,
       "cwSctFileMgmtEntry": cwSctFileMgmtEntry,
       "cwSctCardType": cwSctCardType,
       "cwSctType": cwSctType,
       "cwSctId": cwSctId,
       "cwSctMajorVersion": cwSctMajorVersion,
       "cwSctFileName": cwSctFileName,
       "cwSctFileMinorVersion": cwSctFileMinorVersion,
       "cwSctFileChecksum": cwSctFileChecksum,
       "cwSctFileDescription": cwSctFileDescription,
       "cwSctFileOperStatus": cwSctFileOperStatus,
       "cwSctFileRowStatus": cwSctFileRowStatus,
       "ciscoWanSctMgmtMIBConformance": ciscoWanSctMgmtMIBConformance,
       "ciscoWanSctMgmtMIBCompliances": ciscoWanSctMgmtMIBCompliances,
       "cwSctFileMgmtMIBCompliance": cwSctFileMgmtMIBCompliance,
       "ciscoWanSctMgmtMIBGroups": ciscoWanSctMgmtMIBGroups,
       "cwSctFileMgmtObjectGroup": cwSctFileMgmtObjectGroup}
)
