# SNMP MIB module (CISCO-LWAPP-NETFLOW-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-LWAPP-NETFLOW-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:46:49 2026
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

(InetAddress,
 InetAddressType,
 InetPortNumber) = mibBuilder.importSymbols(
    "INET-ADDRESS-MIB",
    "InetAddress",
    "InetAddressType",
    "InetPortNumber")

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

ciscoLwappNetflowMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 840)
)
if mibBuilder.loadTexts:
    ciscoLwappNetflowMIB.setRevisions(
        ("2017-04-27 00:00",)
    )
if mibBuilder.loadTexts:
    ciscoLwappNetflowMIB.setLastUpdated("201704270000Z")
if mibBuilder.loadTexts:
    ciscoLwappNetflowMIB.setOrganization("Cisco Systems Inc.")
if mibBuilder.loadTexts:
    ciscoLwappNetflowMIB.setContactInfo("Cisco Systems, Customer Service Postal: 170 West Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS Email: cs-snmp@cisco.com")
if mibBuilder.loadTexts:
    ciscoLwappNetflowMIB.setDescription("Netflow is a protocol for collecting IP traffic information from network devices for traffic monitoring. The netflow architecture consists of: -Collector: An entity that collects all the IP traffic info from various network elements -Exporter: A network entity that exports the template of the information that will be exported along with the actual data which maps to the exported template. WLC will play the role of an Exporter. GLOSSARY Access Point ( AP ) An entity that contains an 802.11 medium access control ( MAC ) and physical layer ( PHY ) interface and provides access to the distribution services via the wireless medium for associated clients. LWAPP APs encapsulate all the 802.11 frames in LWAPP frames and sends it to the controller to which it is logically connected to. Central Controller ( CC ) The central entity that terminates the LWAPP protocol tunnel from the LWAPP APs. Throughout this MIB, this entity also referred to as 'controller'. Light Weight Access Point Protocol ( LWAPP ) This is a generic protocol that defines the communication between the Access Points and the controllers. Mobile Node ( MN ) A roaming 802.11 wireless device in a wireless network associated with an access point.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_CiscoLwappNetflowMIBNotifs_ObjectIdentity = ObjectIdentity
ciscoLwappNetflowMIBNotifs = _CiscoLwappNetflowMIBNotifs_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 840, 0)
)
_CiscoLwappNetflowMIBObjects_ObjectIdentity = ObjectIdentity
ciscoLwappNetflowMIBObjects = _CiscoLwappNetflowMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 840, 1)
)
_CiscoLwappNetflowTableObjects_ObjectIdentity = ObjectIdentity
ciscoLwappNetflowTableObjects = _CiscoLwappNetflowTableObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 840, 1, 1)
)
_CLNetflowMonitorTable_Object = MibTable
cLNetflowMonitorTable = _CLNetflowMonitorTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 840, 1, 1, 1)
)
if mibBuilder.loadTexts:
    cLNetflowMonitorTable.setStatus("current")
if mibBuilder.loadTexts:
    cLNetflowMonitorTable.setDescription("This table represents the information about netflow monitor.")
_CLNetflowMonitorEntry_Object = MibTableRow
cLNetflowMonitorEntry = _CLNetflowMonitorEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 840, 1, 1, 1, 1)
)
cLNetflowMonitorEntry.setIndexNames(
    (0, "CISCO-LWAPP-NETFLOW-MIB", "cLNetflowMonitorName"),
)
if mibBuilder.loadTexts:
    cLNetflowMonitorEntry.setStatus("current")
if mibBuilder.loadTexts:
    cLNetflowMonitorEntry.setDescription("An entry containing the configuration attributes of netflow monitor.")


class _CLNetflowMonitorName_Type(SnmpAdminString):
    """Custom type cLNetflowMonitorName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 32),
    )


_CLNetflowMonitorName_Type.__name__ = "SnmpAdminString"
_CLNetflowMonitorName_Object = MibTableColumn
cLNetflowMonitorName = _CLNetflowMonitorName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 840, 1, 1, 1, 1, 1),
    _CLNetflowMonitorName_Type()
)
cLNetflowMonitorName.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cLNetflowMonitorName.setStatus("current")
if mibBuilder.loadTexts:
    cLNetflowMonitorName.setDescription("This object represents the netflow monitor name.")


class _CLNetflowMonitorRecordName_Type(SnmpAdminString):
    """Custom type cLNetflowMonitorRecordName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 32),
    )


_CLNetflowMonitorRecordName_Type.__name__ = "SnmpAdminString"
_CLNetflowMonitorRecordName_Object = MibTableColumn
cLNetflowMonitorRecordName = _CLNetflowMonitorRecordName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 840, 1, 1, 1, 1, 2),
    _CLNetflowMonitorRecordName_Type()
)
cLNetflowMonitorRecordName.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cLNetflowMonitorRecordName.setStatus("current")
if mibBuilder.loadTexts:
    cLNetflowMonitorRecordName.setDescription("This object specifies the netflow monitor record type. 'none' specifies no record name is being used. 'none' should be used to delete record name from monitor.")
_CLNetflowMonitorRowStatus_Type = RowStatus
_CLNetflowMonitorRowStatus_Object = MibTableColumn
cLNetflowMonitorRowStatus = _CLNetflowMonitorRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 840, 1, 1, 1, 1, 3),
    _CLNetflowMonitorRowStatus_Type()
)
cLNetflowMonitorRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cLNetflowMonitorRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cLNetflowMonitorRowStatus.setDescription("This is the status column for this row and is used to create and delete specific instances of rows in this table.")
_CLNetflowExporterTable_Object = MibTable
cLNetflowExporterTable = _CLNetflowExporterTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 840, 1, 1, 2)
)
if mibBuilder.loadTexts:
    cLNetflowExporterTable.setStatus("current")
if mibBuilder.loadTexts:
    cLNetflowExporterTable.setDescription("This table represents the information about netflow exporter.")
_CLNetflowExporterEntry_Object = MibTableRow
cLNetflowExporterEntry = _CLNetflowExporterEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 840, 1, 1, 2, 1)
)
cLNetflowExporterEntry.setIndexNames(
    (0, "CISCO-LWAPP-NETFLOW-MIB", "cLNetflowExporterName"),
)
if mibBuilder.loadTexts:
    cLNetflowExporterEntry.setStatus("current")
if mibBuilder.loadTexts:
    cLNetflowExporterEntry.setDescription("An entry containing the configuration attributes of netflow exporter.")


class _CLNetflowExporterName_Type(SnmpAdminString):
    """Custom type cLNetflowExporterName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 32),
    )


_CLNetflowExporterName_Type.__name__ = "SnmpAdminString"
_CLNetflowExporterName_Object = MibTableColumn
cLNetflowExporterName = _CLNetflowExporterName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 840, 1, 1, 2, 1, 1),
    _CLNetflowExporterName_Type()
)
cLNetflowExporterName.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cLNetflowExporterName.setStatus("current")
if mibBuilder.loadTexts:
    cLNetflowExporterName.setDescription("This object represents the netflow exporter name.")
_CLNetflowExporterIPAddressType_Type = InetAddressType
_CLNetflowExporterIPAddressType_Object = MibTableColumn
cLNetflowExporterIPAddressType = _CLNetflowExporterIPAddressType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 840, 1, 1, 2, 1, 2),
    _CLNetflowExporterIPAddressType_Type()
)
cLNetflowExporterIPAddressType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cLNetflowExporterIPAddressType.setStatus("current")
if mibBuilder.loadTexts:
    cLNetflowExporterIPAddressType.setDescription("This object specifies the netflow exporter IP address type.")
_CLNetflowExporterIPAddress_Type = InetAddress
_CLNetflowExporterIPAddress_Object = MibTableColumn
cLNetflowExporterIPAddress = _CLNetflowExporterIPAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 840, 1, 1, 2, 1, 3),
    _CLNetflowExporterIPAddress_Type()
)
cLNetflowExporterIPAddress.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cLNetflowExporterIPAddress.setStatus("current")
if mibBuilder.loadTexts:
    cLNetflowExporterIPAddress.setDescription("This object specifies the netflow exporter IP address.")
_CLNetflowExporterPortNumber_Type = InetPortNumber
_CLNetflowExporterPortNumber_Object = MibTableColumn
cLNetflowExporterPortNumber = _CLNetflowExporterPortNumber_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 840, 1, 1, 2, 1, 4),
    _CLNetflowExporterPortNumber_Type()
)
cLNetflowExporterPortNumber.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cLNetflowExporterPortNumber.setStatus("current")
if mibBuilder.loadTexts:
    cLNetflowExporterPortNumber.setDescription("This object specifies the netflow exporter port number.")
_CLNetflowExporterRowStatus_Type = RowStatus
_CLNetflowExporterRowStatus_Object = MibTableColumn
cLNetflowExporterRowStatus = _CLNetflowExporterRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 840, 1, 1, 2, 1, 5),
    _CLNetflowExporterRowStatus_Type()
)
cLNetflowExporterRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cLNetflowExporterRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cLNetflowExporterRowStatus.setDescription("This is the status column for this row and is used to create and delete specific instances of rows in this table.")
_CLNetflowMonitorMappingTable_Object = MibTable
cLNetflowMonitorMappingTable = _CLNetflowMonitorMappingTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 840, 1, 1, 3)
)
if mibBuilder.loadTexts:
    cLNetflowMonitorMappingTable.setStatus("current")
if mibBuilder.loadTexts:
    cLNetflowMonitorMappingTable.setDescription("This table represents the netflow monitor and exporter association.")
_CLNetflowMonitorMappingEntry_Object = MibTableRow
cLNetflowMonitorMappingEntry = _CLNetflowMonitorMappingEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 840, 1, 1, 3, 1)
)
cLNetflowMonitorMappingEntry.setIndexNames(
    (0, "CISCO-LWAPP-NETFLOW-MIB", "cLNetflowMonitorName"),
    (0, "CISCO-LWAPP-NETFLOW-MIB", "cLNetflowMonitorMappingExporterName"),
)
if mibBuilder.loadTexts:
    cLNetflowMonitorMappingEntry.setStatus("current")
if mibBuilder.loadTexts:
    cLNetflowMonitorMappingEntry.setDescription("An entry containing the association between netflow monitor and exporter.")


class _CLNetflowMonitorMappingExporterName_Type(SnmpAdminString):
    """Custom type cLNetflowMonitorMappingExporterName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 32),
    )


_CLNetflowMonitorMappingExporterName_Type.__name__ = "SnmpAdminString"
_CLNetflowMonitorMappingExporterName_Object = MibTableColumn
cLNetflowMonitorMappingExporterName = _CLNetflowMonitorMappingExporterName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 840, 1, 1, 3, 1, 1),
    _CLNetflowMonitorMappingExporterName_Type()
)
cLNetflowMonitorMappingExporterName.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cLNetflowMonitorMappingExporterName.setStatus("current")
if mibBuilder.loadTexts:
    cLNetflowMonitorMappingExporterName.setDescription("This object represents the netflow exporter name.")
_CLNetflowMonitorMappingRowStatus_Type = RowStatus
_CLNetflowMonitorMappingRowStatus_Object = MibTableColumn
cLNetflowMonitorMappingRowStatus = _CLNetflowMonitorMappingRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 840, 1, 1, 3, 1, 2),
    _CLNetflowMonitorMappingRowStatus_Type()
)
cLNetflowMonitorMappingRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cLNetflowMonitorMappingRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cLNetflowMonitorMappingRowStatus.setDescription("This is the status column for this row and is used to create and delete specific instances of rows in this table.")
_CiscoLwappNetflowMIBConform_ObjectIdentity = ObjectIdentity
ciscoLwappNetflowMIBConform = _CiscoLwappNetflowMIBConform_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 840, 2)
)
_CiscoLwappNetflowMIBCompliances_ObjectIdentity = ObjectIdentity
ciscoLwappNetflowMIBCompliances = _CiscoLwappNetflowMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 840, 2, 1)
)
_CiscoLwappNetflowMIBGroups_ObjectIdentity = ObjectIdentity
ciscoLwappNetflowMIBGroups = _CiscoLwappNetflowMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 840, 2, 2)
)

# Managed Objects groups

cLNetflowConfigGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 840, 2, 2, 1)
)
cLNetflowConfigGroup.setObjects(
      *(("CISCO-LWAPP-NETFLOW-MIB", "cLNetflowMonitorName"),
        ("CISCO-LWAPP-NETFLOW-MIB", "cLNetflowMonitorRecordName"),
        ("CISCO-LWAPP-NETFLOW-MIB", "cLNetflowMonitorRowStatus"),
        ("CISCO-LWAPP-NETFLOW-MIB", "cLNetflowExporterName"),
        ("CISCO-LWAPP-NETFLOW-MIB", "cLNetflowExporterIPAddressType"),
        ("CISCO-LWAPP-NETFLOW-MIB", "cLNetflowExporterIPAddress"),
        ("CISCO-LWAPP-NETFLOW-MIB", "cLNetflowExporterPortNumber"),
        ("CISCO-LWAPP-NETFLOW-MIB", "cLNetflowExporterRowStatus"),
        ("CISCO-LWAPP-NETFLOW-MIB", "cLNetflowMonitorMappingExporterName"),
        ("CISCO-LWAPP-NETFLOW-MIB", "cLNetflowMonitorMappingRowStatus"))
)
if mibBuilder.loadTexts:
    cLNetflowConfigGroup.setStatus("current")
if mibBuilder.loadTexts:
    cLNetflowConfigGroup.setDescription("This is a collection of objects which can be configured to control netflow parameters.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

ciscoLwappNetflowMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 840, 2, 1, 1)
)
ciscoLwappNetflowMIBCompliance.setObjects(
    ("CISCO-LWAPP-NETFLOW-MIB", "cLNetflowConfigGroup")
)
if mibBuilder.loadTexts:
    ciscoLwappNetflowMIBCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoLwappNetflowMIBCompliance.setDescription("The compliance statement for the SNMP entities that implement the ciscoLwappNetflowMIB module.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-LWAPP-NETFLOW-MIB",
    **{"ciscoLwappNetflowMIB": ciscoLwappNetflowMIB,
       "ciscoLwappNetflowMIBNotifs": ciscoLwappNetflowMIBNotifs,
       "ciscoLwappNetflowMIBObjects": ciscoLwappNetflowMIBObjects,
       "ciscoLwappNetflowTableObjects": ciscoLwappNetflowTableObjects,
       "cLNetflowMonitorTable": cLNetflowMonitorTable,
       "cLNetflowMonitorEntry": cLNetflowMonitorEntry,
       "cLNetflowMonitorName": cLNetflowMonitorName,
       "cLNetflowMonitorRecordName": cLNetflowMonitorRecordName,
       "cLNetflowMonitorRowStatus": cLNetflowMonitorRowStatus,
       "cLNetflowExporterTable": cLNetflowExporterTable,
       "cLNetflowExporterEntry": cLNetflowExporterEntry,
       "cLNetflowExporterName": cLNetflowExporterName,
       "cLNetflowExporterIPAddressType": cLNetflowExporterIPAddressType,
       "cLNetflowExporterIPAddress": cLNetflowExporterIPAddress,
       "cLNetflowExporterPortNumber": cLNetflowExporterPortNumber,
       "cLNetflowExporterRowStatus": cLNetflowExporterRowStatus,
       "cLNetflowMonitorMappingTable": cLNetflowMonitorMappingTable,
       "cLNetflowMonitorMappingEntry": cLNetflowMonitorMappingEntry,
       "cLNetflowMonitorMappingExporterName": cLNetflowMonitorMappingExporterName,
       "cLNetflowMonitorMappingRowStatus": cLNetflowMonitorMappingRowStatus,
       "ciscoLwappNetflowMIBConform": ciscoLwappNetflowMIBConform,
       "ciscoLwappNetflowMIBCompliances": ciscoLwappNetflowMIBCompliances,
       "ciscoLwappNetflowMIBCompliance": ciscoLwappNetflowMIBCompliance,
       "ciscoLwappNetflowMIBGroups": ciscoLwappNetflowMIBGroups,
       "cLNetflowConfigGroup": cLNetflowConfigGroup}
)
