# SNMP MIB module (CISCO-MODULE-VIRTUALIZATION-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-MODULE-VIRTUALIZATION-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:51:52 2026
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

(CiscoResourceClass,) = mibBuilder.importSymbols(
    "CISCO-L4L7MODULE-RESOURCE-LIMIT-MIB",
    "CiscoResourceClass")

(ciscoMgmt,) = mibBuilder.importSymbols(
    "CISCO-SMI",
    "ciscoMgmt")

(CiscoURLString,) = mibBuilder.importSymbols(
    "CISCO-TC",
    "CiscoURLString")

(entPhysicalIndex,) = mibBuilder.importSymbols(
    "ENTITY-MIB",
    "entPhysicalIndex")

(IANAifType,) = mibBuilder.importSymbols(
    "IANAifType-MIB",
    "IANAifType")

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
 StorageType,
 TextualConvention,
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "RowStatus",
    "StorageType",
    "TextualConvention",
    "TruthValue")


# MODULE-IDENTITY

ciscoModuleVirtualizationMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 472)
)
if mibBuilder.loadTexts:
    ciscoModuleVirtualizationMIB.setRevisions(
        ("2006-05-29 00:00",
         "2005-12-12 00:00")
    )
if mibBuilder.loadTexts:
    ciscoModuleVirtualizationMIB.setLastUpdated("200605290000Z")
if mibBuilder.loadTexts:
    ciscoModuleVirtualizationMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoModuleVirtualizationMIB.setContactInfo(" Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-l4l7security@cisco.com")
if mibBuilder.loadTexts:
    ciscoModuleVirtualizationMIB.setDescription("This MIB provides a way to create virtual contexts, and managing them. A virtual context is logical partition of a physical device. The Virtual context provide different type of services and can be managed independently. Each virtual context is an independent entity, with its own configuration and supports almost all the options that can be configured on stand-alone hardware. Each context can have a separate management IP address that the user can Telnet/SSH into and send other requests(SNMP, FTP etc). This MIB contains tables for creating/deleting virtual contexts and assigning interfaces and/or interface ranges to virtual contexts.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_CmVirtualizationNotifs_ObjectIdentity = ObjectIdentity
cmVirtualizationNotifs = _CmVirtualizationNotifs_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 472, 0)
)
_CmVirtualizationMIBObjects_ObjectIdentity = ObjectIdentity
cmVirtualizationMIBObjects = _CmVirtualizationMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 472, 1)
)
_CmVirtualContext_ObjectIdentity = ObjectIdentity
cmVirtualContext = _CmVirtualContext_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 472, 1, 1)
)
_CmVirtualContextTable_Object = MibTable
cmVirtualContextTable = _CmVirtualContextTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 472, 1, 1, 1)
)
if mibBuilder.loadTexts:
    cmVirtualContextTable.setStatus("current")
if mibBuilder.loadTexts:
    cmVirtualContextTable.setDescription("This is the virtual context table. A virtual context can be created for a module. This table is used for creating/deleting virtual contexts. The entries can be created/deleted by SNMP and/or by console commands.")
_CmVirtualContextEntry_Object = MibTableRow
cmVirtualContextEntry = _CmVirtualContextEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 472, 1, 1, 1, 1)
)
cmVirtualContextEntry.setIndexNames(
    (0, "ENTITY-MIB", "entPhysicalIndex"),
    (0, "CISCO-MODULE-VIRTUALIZATION-MIB", "cmVirtContextName"),
)
if mibBuilder.loadTexts:
    cmVirtualContextEntry.setStatus("current")
if mibBuilder.loadTexts:
    cmVirtualContextEntry.setDescription("An entry in virtual context table. Each entry provides information about a particular virtual context. To create a virtual context, following procedure is used: - choose the appropriate value for entPhysicalIndex to point to an entry(with entPhysicaClass = 'module') in entPhysicalTable. - specify the name of the virtual context. - create an entry in the table by specifying ciscoVirtualContextRowStatus value of 'createAndGo' or 'createAndWait'. One or more virtual contexts can be created in a module. Each of these contexts are identified by a unique name. Resources can be assigned/mapped to each virtual context. Configurations and Monitoring can be done each virtual context independent of each other. Configuration changes in one virtual context will not affect other.")
_CmVirtContextName_Type = SnmpAdminString
_CmVirtContextName_Object = MibTableColumn
cmVirtContextName = _CmVirtContextName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 472, 1, 1, 1, 1, 1),
    _CmVirtContextName_Type()
)
cmVirtContextName.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cmVirtContextName.setStatus("current")
if mibBuilder.loadTexts:
    cmVirtContextName.setDescription("This object uniquely identifies a virtual context.")


class _CmVirtContextDescr_Type(SnmpAdminString):
    """Custom type cmVirtContextDescr based on SnmpAdminString"""
    defaultValue = OctetString("")


_CmVirtContextDescr_Type.__name__ = "SnmpAdminString"
_CmVirtContextDescr_Object = MibTableColumn
cmVirtContextDescr = _CmVirtContextDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 472, 1, 1, 1, 1, 2),
    _CmVirtContextDescr_Type()
)
cmVirtContextDescr.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cmVirtContextDescr.setStatus("current")
if mibBuilder.loadTexts:
    cmVirtContextDescr.setDescription("This object is used for configuring the description of virtual context.")
_CmVirtContextURL_Type = CiscoURLString
_CmVirtContextURL_Object = MibTableColumn
cmVirtContextURL = _CmVirtContextURL_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 472, 1, 1, 1, 1, 3),
    _CmVirtContextURL_Type()
)
cmVirtContextURL.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cmVirtContextURL.setStatus("current")
if mibBuilder.loadTexts:
    cmVirtContextURL.setDescription("This object is used for configuring the URL from which virtual context configuration will be downloaded. The configuration contains information on anything that is configured in a virtual context. Some examples of possible values for this object are: disk://[path/]filename ftp://[user[:password]@]server/[path/]filename tftp://server/[path/]filename http://server/[path/]filename https://server/[path/]filename. NOTE: Above list is just an example. It does not specify/limit only these values to be supported.")
_CmVirtContextResourceClass_Type = CiscoResourceClass
_CmVirtContextResourceClass_Object = MibTableColumn
cmVirtContextResourceClass = _CmVirtContextResourceClass_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 472, 1, 1, 1, 1, 4),
    _CmVirtContextResourceClass_Type()
)
cmVirtContextResourceClass.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cmVirtContextResourceClass.setStatus("current")
if mibBuilder.loadTexts:
    cmVirtContextResourceClass.setReference("cmResourceClassTable in CISCO-RESOURCE-LIMIT-MIB.")
if mibBuilder.loadTexts:
    cmVirtContextResourceClass.setDescription("This object is used for assigning a resource class to a context. The resource class contains information on the resources that are managed/applicable to a context. The type of resources that may be applicable are governed by the CiscoResourceClass TEXTUAL CONVENTION. This object value must correspond to an entry in cmResourceClassTable.")


class _CmVirtContextStorageType_Type(StorageType):
    """Custom type cmVirtContextStorageType based on StorageType"""
    defaultValue = 3


_CmVirtContextStorageType_Type.__name__ = "StorageType"
_CmVirtContextStorageType_Object = MibTableColumn
cmVirtContextStorageType = _CmVirtContextStorageType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 472, 1, 1, 1, 1, 5),
    _CmVirtContextStorageType_Type()
)
cmVirtContextStorageType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cmVirtContextStorageType.setStatus("current")
if mibBuilder.loadTexts:
    cmVirtContextStorageType.setDescription("The storage type for this conceptual row. Conceptual rows having the value 'permanent' need not allow write-access to any columnar objects in the row.")
_CmVirtContextRowStatus_Type = RowStatus
_CmVirtContextRowStatus_Object = MibTableColumn
cmVirtContextRowStatus = _CmVirtContextRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 472, 1, 1, 1, 1, 6),
    _CmVirtContextRowStatus_Type()
)
cmVirtContextRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cmVirtContextRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cmVirtContextRowStatus.setDescription("This object is used for creating/deleting entries in this table.")
_CmVirtContextIfMapTable_Object = MibTable
cmVirtContextIfMapTable = _CmVirtContextIfMapTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 472, 1, 1, 2)
)
if mibBuilder.loadTexts:
    cmVirtContextIfMapTable.setStatus("current")
if mibBuilder.loadTexts:
    cmVirtContextIfMapTable.setDescription("This table is used for assigning interfaces to a virtual context. This table will configure the set of interfaces that can be used by a virtual context.")
_CmVirtContextIfMapEntry_Object = MibTableRow
cmVirtContextIfMapEntry = _CmVirtContextIfMapEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 472, 1, 1, 2, 1)
)
cmVirtContextIfMapEntry.setIndexNames(
    (0, "CISCO-MODULE-VIRTUALIZATION-MIB", "cmVirtContextName"),
    (0, "CISCO-MODULE-VIRTUALIZATION-MIB", "cmVirtContextIfMapType"),
    (0, "CISCO-MODULE-VIRTUALIZATION-MIB", "cmVirtContextIfMapIdLow"),
)
if mibBuilder.loadTexts:
    cmVirtContextIfMapEntry.setStatus("current")
if mibBuilder.loadTexts:
    cmVirtContextIfMapEntry.setDescription("An entry in Interface Map table. Each entry represents the interface or interface range that are assigned to a virtual context.")
_CmVirtContextIfMapType_Type = IANAifType
_CmVirtContextIfMapType_Object = MibTableColumn
cmVirtContextIfMapType = _CmVirtContextIfMapType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 472, 1, 1, 2, 1, 1),
    _CmVirtContextIfMapType_Type()
)
cmVirtContextIfMapType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cmVirtContextIfMapType.setStatus("current")
if mibBuilder.loadTexts:
    cmVirtContextIfMapType.setDescription("This object specifies the interface type for which cmVirtContextIfMapIdHigh and cmVirtContextIfMapIdLow are applicable.")
_CmVirtContextIfMapIdLow_Type = Unsigned32
_CmVirtContextIfMapIdLow_Object = MibTableColumn
cmVirtContextIfMapIdLow = _CmVirtContextIfMapIdLow_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 472, 1, 1, 2, 1, 2),
    _CmVirtContextIfMapIdLow_Type()
)
cmVirtContextIfMapIdLow.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cmVirtContextIfMapIdLow.setStatus("current")
if mibBuilder.loadTexts:
    cmVirtContextIfMapIdLow.setDescription("This object specifies the interface that can be assigned to a context. This object either represents an interface or lower value of the interface range.")
_CmVirtContextIfMapIdHigh_Type = Unsigned32
_CmVirtContextIfMapIdHigh_Object = MibTableColumn
cmVirtContextIfMapIdHigh = _CmVirtContextIfMapIdHigh_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 472, 1, 1, 2, 1, 3),
    _CmVirtContextIfMapIdHigh_Type()
)
cmVirtContextIfMapIdHigh.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cmVirtContextIfMapIdHigh.setStatus("current")
if mibBuilder.loadTexts:
    cmVirtContextIfMapIdHigh.setDescription("This object specifies the interface that will be assigned to a virtual context. The non-zero value specifies the upper value of the interface range. This value must be greater than the value in cmVirtContextIfMapIdLow. The value zero specifies that value specified in cmVirtContextIfMapIdLow is assigned.")


class _CmVirtContextIfMapStorageType_Type(StorageType):
    """Custom type cmVirtContextIfMapStorageType based on StorageType"""
    defaultValue = 3


_CmVirtContextIfMapStorageType_Type.__name__ = "StorageType"
_CmVirtContextIfMapStorageType_Object = MibTableColumn
cmVirtContextIfMapStorageType = _CmVirtContextIfMapStorageType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 472, 1, 1, 2, 1, 4),
    _CmVirtContextIfMapStorageType_Type()
)
cmVirtContextIfMapStorageType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cmVirtContextIfMapStorageType.setStatus("current")
if mibBuilder.loadTexts:
    cmVirtContextIfMapStorageType.setDescription("The storage type for this conceptual row. Conceptual rows having the value 'permanent' need not allow write-access to any columnar objects in the row.")
_CmVirtContextIfMapRowStatus_Type = RowStatus
_CmVirtContextIfMapRowStatus_Object = MibTableColumn
cmVirtContextIfMapRowStatus = _CmVirtContextIfMapRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 472, 1, 1, 2, 1, 5),
    _CmVirtContextIfMapRowStatus_Type()
)
cmVirtContextIfMapRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cmVirtContextIfMapRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cmVirtContextIfMapRowStatus.setDescription("This object is used for creating/deleting entries in this table.")
_CmVirtualContextNotifControl_ObjectIdentity = ObjectIdentity
cmVirtualContextNotifControl = _CmVirtualContextNotifControl_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 472, 1, 2)
)
_CmVirtContextNotifEnable_Type = TruthValue
_CmVirtContextNotifEnable_Object = MibScalar
cmVirtContextNotifEnable = _CmVirtContextNotifEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 472, 1, 2, 1),
    _CmVirtContextNotifEnable_Type()
)
cmVirtContextNotifEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cmVirtContextNotifEnable.setStatus("current")
if mibBuilder.loadTexts:
    cmVirtContextNotifEnable.setDescription("This object is used for enabling/disabling notifications related to virtual context.")
_CmVirtualContextNotifObjects_ObjectIdentity = ObjectIdentity
cmVirtualContextNotifObjects = _CmVirtualContextNotifObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 472, 1, 3)
)
_CmNotifVirtContextName_Type = SnmpAdminString
_CmNotifVirtContextName_Object = MibScalar
cmNotifVirtContextName = _CmNotifVirtContextName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 472, 1, 3, 1),
    _CmNotifVirtContextName_Type()
)
cmNotifVirtContextName.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    cmNotifVirtContextName.setStatus("current")
if mibBuilder.loadTexts:
    cmNotifVirtContextName.setDescription("This object is used in notifications only. This object contains the virtual context name. (i.e. value of cmVirtContextName).")
_CmVirtualizationMIBConformance_ObjectIdentity = ObjectIdentity
cmVirtualizationMIBConformance = _CmVirtualizationMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 472, 2)
)
_CmVirtualizationCompliances_ObjectIdentity = ObjectIdentity
cmVirtualizationCompliances = _CmVirtualizationCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 472, 2, 1)
)
_CmVirtualizationGroups_ObjectIdentity = ObjectIdentity
cmVirtualizationGroups = _CmVirtualizationGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 472, 2, 2)
)

# Managed Objects groups

cmVirtContextconfigGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 472, 2, 2, 1)
)
cmVirtContextconfigGroup.setObjects(
      *(("CISCO-MODULE-VIRTUALIZATION-MIB", "cmVirtContextDescr"),
        ("CISCO-MODULE-VIRTUALIZATION-MIB", "cmVirtContextURL"),
        ("CISCO-MODULE-VIRTUALIZATION-MIB", "cmVirtContextResourceClass"),
        ("CISCO-MODULE-VIRTUALIZATION-MIB", "cmVirtContextStorageType"),
        ("CISCO-MODULE-VIRTUALIZATION-MIB", "cmVirtContextRowStatus"))
)
if mibBuilder.loadTexts:
    cmVirtContextconfigGroup.setStatus("current")
if mibBuilder.loadTexts:
    cmVirtContextconfigGroup.setDescription("The collection of objects which are used to represent virtual contexts in a virtualized system.")

cmVirtContextIfMapGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 472, 2, 2, 2)
)
cmVirtContextIfMapGroup.setObjects(
      *(("CISCO-MODULE-VIRTUALIZATION-MIB", "cmVirtContextIfMapIdHigh"),
        ("CISCO-MODULE-VIRTUALIZATION-MIB", "cmVirtContextIfMapStorageType"),
        ("CISCO-MODULE-VIRTUALIZATION-MIB", "cmVirtContextIfMapRowStatus"))
)
if mibBuilder.loadTexts:
    cmVirtContextIfMapGroup.setStatus("current")
if mibBuilder.loadTexts:
    cmVirtContextIfMapGroup.setDescription("The collection of objects which are used for assigning interfaces to a virtual context.")

cmVirtContextNotifControlGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 472, 2, 2, 3)
)
cmVirtContextNotifControlGroup.setObjects(
    ("CISCO-MODULE-VIRTUALIZATION-MIB", "cmVirtContextNotifEnable")
)
if mibBuilder.loadTexts:
    cmVirtContextNotifControlGroup.setStatus("current")
if mibBuilder.loadTexts:
    cmVirtContextNotifControlGroup.setDescription("The collection of object to control notifications that are sent.")

cmVirtContextNotifObjectsGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 472, 2, 2, 4)
)
cmVirtContextNotifObjectsGroup.setObjects(
    ("CISCO-MODULE-VIRTUALIZATION-MIB", "cmNotifVirtContextName")
)
if mibBuilder.loadTexts:
    cmVirtContextNotifObjectsGroup.setStatus("current")
if mibBuilder.loadTexts:
    cmVirtContextNotifObjectsGroup.setDescription("The collection of objects sent only in notifications.")


# Notification objects

cmVirtContextAdded = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 472, 0, 1)
)
cmVirtContextAdded.setObjects(
    ("CISCO-MODULE-VIRTUALIZATION-MIB", "cmNotifVirtContextName")
)
if mibBuilder.loadTexts:
    cmVirtContextAdded.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cmVirtContextAdded.setDescription("This notifications will be sent when a virtual context is added.")

cmVirtContextRemoved = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 472, 0, 2)
)
cmVirtContextRemoved.setObjects(
    ("CISCO-MODULE-VIRTUALIZATION-MIB", "cmNotifVirtContextName")
)
if mibBuilder.loadTexts:
    cmVirtContextRemoved.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cmVirtContextRemoved.setDescription("This notifications will be sent when a virtual context is removed/deleted.")


# Notifications groups

cmVirtContextNotificationGroup = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 472, 2, 2, 5)
)
cmVirtContextNotificationGroup.setObjects(
      *(("CISCO-MODULE-VIRTUALIZATION-MIB", "cmVirtContextAdded"),
        ("CISCO-MODULE-VIRTUALIZATION-MIB", "cmVirtContextRemoved"))
)
if mibBuilder.loadTexts:
    cmVirtContextNotificationGroup.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cmVirtContextNotificationGroup.setDescription("The collection of objects which are used to represent virtual contexts in a virtualized system.")


# Agent capabilities


# Module compliance

cmVirtualizationCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 472, 2, 1, 1)
)
cmVirtualizationCompliance.setObjects(
      *(("CISCO-MODULE-VIRTUALIZATION-MIB", "cmVirtContextconfigGroup"),
        ("CISCO-MODULE-VIRTUALIZATION-MIB", "cmVirtContextIfMapGroup"),
        ("CISCO-MODULE-VIRTUALIZATION-MIB", "cmVirtContextNotifControlGroup"),
        ("CISCO-MODULE-VIRTUALIZATION-MIB", "cmVirtContextNotificationGroup"))
)
if mibBuilder.loadTexts:
    cmVirtualizationCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cmVirtualizationCompliance.setDescription("The compliance statement for SNMP entities which implement virtualization MIB.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-MODULE-VIRTUALIZATION-MIB",
    **{"ciscoModuleVirtualizationMIB": ciscoModuleVirtualizationMIB,
       "cmVirtualizationNotifs": cmVirtualizationNotifs,
       "cmVirtContextAdded": cmVirtContextAdded,
       "cmVirtContextRemoved": cmVirtContextRemoved,
       "cmVirtualizationMIBObjects": cmVirtualizationMIBObjects,
       "cmVirtualContext": cmVirtualContext,
       "cmVirtualContextTable": cmVirtualContextTable,
       "cmVirtualContextEntry": cmVirtualContextEntry,
       "cmVirtContextName": cmVirtContextName,
       "cmVirtContextDescr": cmVirtContextDescr,
       "cmVirtContextURL": cmVirtContextURL,
       "cmVirtContextResourceClass": cmVirtContextResourceClass,
       "cmVirtContextStorageType": cmVirtContextStorageType,
       "cmVirtContextRowStatus": cmVirtContextRowStatus,
       "cmVirtContextIfMapTable": cmVirtContextIfMapTable,
       "cmVirtContextIfMapEntry": cmVirtContextIfMapEntry,
       "cmVirtContextIfMapType": cmVirtContextIfMapType,
       "cmVirtContextIfMapIdLow": cmVirtContextIfMapIdLow,
       "cmVirtContextIfMapIdHigh": cmVirtContextIfMapIdHigh,
       "cmVirtContextIfMapStorageType": cmVirtContextIfMapStorageType,
       "cmVirtContextIfMapRowStatus": cmVirtContextIfMapRowStatus,
       "cmVirtualContextNotifControl": cmVirtualContextNotifControl,
       "cmVirtContextNotifEnable": cmVirtContextNotifEnable,
       "cmVirtualContextNotifObjects": cmVirtualContextNotifObjects,
       "cmNotifVirtContextName": cmNotifVirtContextName,
       "cmVirtualizationMIBConformance": cmVirtualizationMIBConformance,
       "cmVirtualizationCompliances": cmVirtualizationCompliances,
       "cmVirtualizationCompliance": cmVirtualizationCompliance,
       "cmVirtualizationGroups": cmVirtualizationGroups,
       "cmVirtContextconfigGroup": cmVirtContextconfigGroup,
       "cmVirtContextIfMapGroup": cmVirtContextIfMapGroup,
       "cmVirtContextNotifControlGroup": cmVirtContextNotifControlGroup,
       "cmVirtContextNotifObjectsGroup": cmVirtContextNotifObjectsGroup,
       "cmVirtContextNotificationGroup": cmVirtContextNotificationGroup}
)
