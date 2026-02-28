# SNMP MIB module (CISCO-CDSTV-SERVICES-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-CDSTV-SERVICES-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:09:43 2026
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
 TextualConvention,
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "TextualConvention",
    "TruthValue")


# MODULE-IDENTITY

ciscoCdstvServicesMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 729)
)
if mibBuilder.loadTexts:
    ciscoCdstvServicesMIB.setRevisions(
        ("2010-03-29 00:00",)
    )
if mibBuilder.loadTexts:
    ciscoCdstvServicesMIB.setLastUpdated("201003290000Z")
if mibBuilder.loadTexts:
    ciscoCdstvServicesMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoCdstvServicesMIB.setContactInfo("Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-cds@cisco.com")
if mibBuilder.loadTexts:
    ciscoCdstvServicesMIB.setDescription("This MIB module defines service monitoring objects that faciliate the management of the Cisco Content Delivery System for TV (CDS-TV) product family. CDS-TV is a suite of products and software applications providing ingest, storage, caching, streaming, playout and on-demand delivery of video to television or set-top-box clients. Abbreviations: CDS Content Delivery System ISA Interactive Services Architecture ISV Integrated Streamer-Vault FSI File Service Interface MSA Managed Services Architecture RTSP Real-Time Streaming Protocol")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_CiscoCdstvServicesMIBNotifs_ObjectIdentity = ObjectIdentity
ciscoCdstvServicesMIBNotifs = _CiscoCdstvServicesMIBNotifs_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 729, 0)
)
_CiscoCdstvServicesMIBObjects_ObjectIdentity = ObjectIdentity
ciscoCdstvServicesMIBObjects = _CiscoCdstvServicesMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 729, 1)
)
_CdstvServicesMonitorTable_Object = MibTable
cdstvServicesMonitorTable = _CdstvServicesMonitorTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 729, 1, 1)
)
if mibBuilder.loadTexts:
    cdstvServicesMonitorTable.setStatus("current")
if mibBuilder.loadTexts:
    cdstvServicesMonitorTable.setDescription("This table lists the services being monitored.")
_CdstvServicesMonitorTableEntry_Object = MibTableRow
cdstvServicesMonitorTableEntry = _CdstvServicesMonitorTableEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 729, 1, 1, 1)
)
cdstvServicesMonitorTableEntry.setIndexNames(
    (0, "CISCO-CDSTV-SERVICES-MIB", "cdstvServicesMonitorIndex"),
)
if mibBuilder.loadTexts:
    cdstvServicesMonitorTableEntry.setStatus("current")
if mibBuilder.loadTexts:
    cdstvServicesMonitorTableEntry.setDescription("An entry (conceptual row) in the cdstvServicesMonitorTable. Each entry represents a service configured to run on the server and its status (whether running or stopped). Rows are added for each configured service and the number of rows does not change for a particular server with a specific configuration.")


class _CdstvServicesMonitorIndex_Type(Unsigned32):
    """Custom type cdstvServicesMonitorIndex based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )


_CdstvServicesMonitorIndex_Type.__name__ = "Unsigned32"
_CdstvServicesMonitorIndex_Object = MibTableColumn
cdstvServicesMonitorIndex = _CdstvServicesMonitorIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 729, 1, 1, 1, 1),
    _CdstvServicesMonitorIndex_Type()
)
cdstvServicesMonitorIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cdstvServicesMonitorIndex.setStatus("current")
if mibBuilder.loadTexts:
    cdstvServicesMonitorIndex.setDescription("A unique identifier for the services being monitored on this device, i.e. streamer, cache, vault or ISV.")
_CdstvServiceName_Type = SnmpAdminString
_CdstvServiceName_Object = MibTableColumn
cdstvServiceName = _CdstvServiceName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 729, 1, 1, 1, 2),
    _CdstvServiceName_Type()
)
cdstvServiceName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdstvServiceName.setStatus("current")
if mibBuilder.loadTexts:
    cdstvServiceName.setDescription("This object indicates the name of the service/process being monitored.")


class _CdstvServiceStatus_Type(Integer32):
    """Custom type cdstvServiceStatus based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("up", 1),
          ("down", 2))
    )


_CdstvServiceStatus_Type.__name__ = "Integer32"
_CdstvServiceStatus_Object = MibTableColumn
cdstvServiceStatus = _CdstvServiceStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 729, 1, 1, 1, 3),
    _CdstvServiceStatus_Type()
)
cdstvServiceStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdstvServiceStatus.setStatus("current")
if mibBuilder.loadTexts:
    cdstvServiceStatus.setDescription("This object indicates the status of the service/process being monitored: up(1), or down(2).")
_CdstvServiceTrapsEnable_ObjectIdentity = ObjectIdentity
cdstvServiceTrapsEnable = _CdstvServiceTrapsEnable_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 729, 1, 2)
)
_CdstvServiceUpNotifEnable_Type = TruthValue
_CdstvServiceUpNotifEnable_Object = MibScalar
cdstvServiceUpNotifEnable = _CdstvServiceUpNotifEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 729, 1, 2, 1),
    _CdstvServiceUpNotifEnable_Type()
)
cdstvServiceUpNotifEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cdstvServiceUpNotifEnable.setStatus("current")
if mibBuilder.loadTexts:
    cdstvServiceUpNotifEnable.setDescription("This object specifies whether cdstvServiceUp notification is generated by the system. Setting this object to 'true' will enable generation of cdstvServiceUp. Setting this object to 'false' will disable generation of cdstvServiceUp.")
_CdstvServiceDownNotifEnable_Type = TruthValue
_CdstvServiceDownNotifEnable_Object = MibScalar
cdstvServiceDownNotifEnable = _CdstvServiceDownNotifEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 729, 1, 2, 2),
    _CdstvServiceDownNotifEnable_Type()
)
cdstvServiceDownNotifEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cdstvServiceDownNotifEnable.setStatus("current")
if mibBuilder.loadTexts:
    cdstvServiceDownNotifEnable.setDescription("This object specifies whether cdstvServiceDown notification is generated by the system. Setting this object to 'true' will enable generation of cdstvServiceDown. Setting this object to 'false' will disable generation of cdstvServiceDown")
_CiscoCdstvServicesMIBConform_ObjectIdentity = ObjectIdentity
ciscoCdstvServicesMIBConform = _CiscoCdstvServicesMIBConform_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 729, 2)
)
_CiscoCdstvServicesMIBCompliances_ObjectIdentity = ObjectIdentity
ciscoCdstvServicesMIBCompliances = _CiscoCdstvServicesMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 729, 2, 1)
)
_CiscoCdstvServicesMIBGroups_ObjectIdentity = ObjectIdentity
ciscoCdstvServicesMIBGroups = _CiscoCdstvServicesMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 729, 2, 2)
)

# Managed Objects groups

ciscoCdstvServicesMIBMainObjectGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 729, 2, 2, 1)
)
ciscoCdstvServicesMIBMainObjectGroup.setObjects(
      *(("CISCO-CDSTV-SERVICES-MIB", "cdstvServiceName"),
        ("CISCO-CDSTV-SERVICES-MIB", "cdstvServiceStatus"))
)
if mibBuilder.loadTexts:
    ciscoCdstvServicesMIBMainObjectGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoCdstvServicesMIBMainObjectGroup.setDescription("A collection of objects that provide status of monitored services.")

ciscoCdstvServicesMIBNotifEnableObjectGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 729, 2, 2, 3)
)
ciscoCdstvServicesMIBNotifEnableObjectGroup.setObjects(
      *(("CISCO-CDSTV-SERVICES-MIB", "cdstvServiceUpNotifEnable"),
        ("CISCO-CDSTV-SERVICES-MIB", "cdstvServiceDownNotifEnable"))
)
if mibBuilder.loadTexts:
    ciscoCdstvServicesMIBNotifEnableObjectGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoCdstvServicesMIBNotifEnableObjectGroup.setDescription("A collection of objects that enable/disable generation of CDS-TV service notifications.")


# Notification objects

cdstvServiceUp = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 729, 0, 1)
)
cdstvServiceUp.setObjects(
    ("CISCO-CDSTV-SERVICES-MIB", "cdstvServiceName")
)
if mibBuilder.loadTexts:
    cdstvServiceUp.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cdstvServiceUp.setDescription("The SNMP entity generates the cdstvServiceUp notification when the status (indicated by the object cdstvServiceStatus) of a service being monitored (indicated by the object cdstvServiceName) changes to 'up'.")

cdstvServiceDown = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 729, 0, 2)
)
cdstvServiceDown.setObjects(
    ("CISCO-CDSTV-SERVICES-MIB", "cdstvServiceName")
)
if mibBuilder.loadTexts:
    cdstvServiceDown.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cdstvServiceDown.setDescription("The SNMP entity generates the cdstvServiceDown notification when the status (indicated by the object cdstvServiceStatus) of a service being monitored (indicated by the object cdstvServiceName), changes to 'down'.")


# Notifications groups

ciscoCdstvServicesMIBNotificationGroup = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 729, 2, 2, 2)
)
ciscoCdstvServicesMIBNotificationGroup.setObjects(
      *(("CISCO-CDSTV-SERVICES-MIB", "cdstvServiceUp"),
        ("CISCO-CDSTV-SERVICES-MIB", "cdstvServiceDown"))
)
if mibBuilder.loadTexts:
    ciscoCdstvServicesMIBNotificationGroup.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoCdstvServicesMIBNotificationGroup.setDescription("A collection of notifications generated by this MIB module.")


# Agent capabilities


# Module compliance

ciscoCdstvServicesMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 729, 2, 1, 1)
)
ciscoCdstvServicesMIBCompliance.setObjects(
      *(("CISCO-CDSTV-SERVICES-MIB", "ciscoCdstvServicesMIBMainObjectGroup"),
        ("CISCO-CDSTV-SERVICES-MIB", "ciscoCdstvServicesMIBNotificationGroup"),
        ("CISCO-CDSTV-SERVICES-MIB", "ciscoCdstvServicesMIBNotifEnableObjectGroup"))
)
if mibBuilder.loadTexts:
    ciscoCdstvServicesMIBCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoCdstvServicesMIBCompliance.setDescription("The compliance statement for the entities which implement the Cisco CDS TV Services MIB.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-CDSTV-SERVICES-MIB",
    **{"ciscoCdstvServicesMIB": ciscoCdstvServicesMIB,
       "ciscoCdstvServicesMIBNotifs": ciscoCdstvServicesMIBNotifs,
       "cdstvServiceUp": cdstvServiceUp,
       "cdstvServiceDown": cdstvServiceDown,
       "ciscoCdstvServicesMIBObjects": ciscoCdstvServicesMIBObjects,
       "cdstvServicesMonitorTable": cdstvServicesMonitorTable,
       "cdstvServicesMonitorTableEntry": cdstvServicesMonitorTableEntry,
       "cdstvServicesMonitorIndex": cdstvServicesMonitorIndex,
       "cdstvServiceName": cdstvServiceName,
       "cdstvServiceStatus": cdstvServiceStatus,
       "cdstvServiceTrapsEnable": cdstvServiceTrapsEnable,
       "cdstvServiceUpNotifEnable": cdstvServiceUpNotifEnable,
       "cdstvServiceDownNotifEnable": cdstvServiceDownNotifEnable,
       "ciscoCdstvServicesMIBConform": ciscoCdstvServicesMIBConform,
       "ciscoCdstvServicesMIBCompliances": ciscoCdstvServicesMIBCompliances,
       "ciscoCdstvServicesMIBCompliance": ciscoCdstvServicesMIBCompliance,
       "ciscoCdstvServicesMIBGroups": ciscoCdstvServicesMIBGroups,
       "ciscoCdstvServicesMIBMainObjectGroup": ciscoCdstvServicesMIBMainObjectGroup,
       "ciscoCdstvServicesMIBNotificationGroup": ciscoCdstvServicesMIBNotificationGroup,
       "ciscoCdstvServicesMIBNotifEnableObjectGroup": ciscoCdstvServicesMIBNotifEnableObjectGroup}
)
