# SNMP MIB module (CISCO-SWITCH-RATE-LIMITER-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-SWITCH-RATE-LIMITER-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 19:07:36 2026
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

(entPhysicalIndex,) = mibBuilder.importSymbols(
    "ENTITY-MIB",
    "entPhysicalIndex")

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
 TextualConvention) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "TextualConvention")


# MODULE-IDENTITY

ciscoSwitchRateLimiterMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 773)
)
if mibBuilder.loadTexts:
    ciscoSwitchRateLimiterMIB.setRevisions(
        ("2011-05-16 00:00",)
    )
if mibBuilder.loadTexts:
    ciscoSwitchRateLimiterMIB.setLastUpdated("201105160000Z")
if mibBuilder.loadTexts:
    ciscoSwitchRateLimiterMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoSwitchRateLimiterMIB.setContactInfo("Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-lan-switch-snmp@cisco.com")
if mibBuilder.loadTexts:
    ciscoSwitchRateLimiterMIB.setDescription("This MIB module defines management objects for the Switch Rate Limiter features on Cisco Layer 2 and Layer 3 devices. Rate limits prevents redirected control packets for egress exceptions from overwhelming the supervisor module on a device.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_CiscoSwitchRateLimiterMIBNotifs_ObjectIdentity = ObjectIdentity
ciscoSwitchRateLimiterMIBNotifs = _CiscoSwitchRateLimiterMIBNotifs_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 773, 0)
)
_CiscoSwitchRateLimiterMIBObjects_ObjectIdentity = ObjectIdentity
ciscoSwitchRateLimiterMIBObjects = _CiscoSwitchRateLimiterMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 773, 1)
)
_CsrlRateLimiterInfo_ObjectIdentity = ObjectIdentity
csrlRateLimiterInfo = _CsrlRateLimiterInfo_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 773, 1, 1)
)
_CsrlRateLimiterClassTable_Object = MibTable
csrlRateLimiterClassTable = _CsrlRateLimiterClassTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 773, 1, 1, 1)
)
if mibBuilder.loadTexts:
    csrlRateLimiterClassTable.setStatus("current")
if mibBuilder.loadTexts:
    csrlRateLimiterClassTable.setDescription("A table containing descriptions of the rate limiter classes supported by the device.")
_CsrlRateLimiterClassEntry_Object = MibTableRow
csrlRateLimiterClassEntry = _CsrlRateLimiterClassEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 773, 1, 1, 1, 1)
)
csrlRateLimiterClassEntry.setIndexNames(
    (0, "CISCO-SWITCH-RATE-LIMITER-MIB", "csrlRateLimiterClassId"),
)
if mibBuilder.loadTexts:
    csrlRateLimiterClassEntry.setStatus("current")
if mibBuilder.loadTexts:
    csrlRateLimiterClassEntry.setDescription("A conceptual row containing the description of a particular rate limiter class.")


class _CsrlRateLimiterClassId_Type(Unsigned32):
    """Custom type csrlRateLimiterClassId based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )


_CsrlRateLimiterClassId_Type.__name__ = "Unsigned32"
_CsrlRateLimiterClassId_Object = MibTableColumn
csrlRateLimiterClassId = _CsrlRateLimiterClassId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 773, 1, 1, 1, 1, 1),
    _CsrlRateLimiterClassId_Type()
)
csrlRateLimiterClassId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    csrlRateLimiterClassId.setStatus("current")
if mibBuilder.loadTexts:
    csrlRateLimiterClassId.setDescription("An arbitrary positive integer value that uniquely identifies a rate limiter class.")
_CsrlRateLimiterClassDescr_Type = SnmpAdminString
_CsrlRateLimiterClassDescr_Object = MibTableColumn
csrlRateLimiterClassDescr = _CsrlRateLimiterClassDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 773, 1, 1, 1, 1, 2),
    _CsrlRateLimiterClassDescr_Type()
)
csrlRateLimiterClassDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csrlRateLimiterClassDescr.setStatus("current")
if mibBuilder.loadTexts:
    csrlRateLimiterClassDescr.setDescription("This object indicates the description of the rate limiter class.")
_CsrlGlobalRateLimiter_ObjectIdentity = ObjectIdentity
csrlGlobalRateLimiter = _CsrlGlobalRateLimiter_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 773, 1, 2)
)
_CsrlGlobalRateLimiterTable_Object = MibTable
csrlGlobalRateLimiterTable = _CsrlGlobalRateLimiterTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 773, 1, 2, 1)
)
if mibBuilder.loadTexts:
    csrlGlobalRateLimiterTable.setStatus("current")
if mibBuilder.loadTexts:
    csrlGlobalRateLimiterTable.setDescription("A table containing global configuration and statistics of rate limiter classes.")
_CsrlGlobalRateLimiterEntry_Object = MibTableRow
csrlGlobalRateLimiterEntry = _CsrlGlobalRateLimiterEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 773, 1, 2, 1, 1)
)
csrlGlobalRateLimiterEntry.setIndexNames(
    (0, "CISCO-SWITCH-RATE-LIMITER-MIB", "csrlRateLimiterClassId"),
)
if mibBuilder.loadTexts:
    csrlGlobalRateLimiterEntry.setStatus("current")
if mibBuilder.loadTexts:
    csrlGlobalRateLimiterEntry.setDescription("A conceptual row containing global management information of a particular rate limiter class.")


class _CsrlGlobalRateLimiterConfigured_Type(Integer32):
    """Custom type csrlGlobalRateLimiterConfigured based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(-1, -1),
        ValueRangeConstraint(0, 2147483647),
    )


_CsrlGlobalRateLimiterConfigured_Type.__name__ = "Integer32"
_CsrlGlobalRateLimiterConfigured_Object = MibTableColumn
csrlGlobalRateLimiterConfigured = _CsrlGlobalRateLimiterConfigured_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 773, 1, 2, 1, 1, 1),
    _CsrlGlobalRateLimiterConfigured_Type()
)
csrlGlobalRateLimiterConfigured.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    csrlGlobalRateLimiterConfigured.setStatus("current")
if mibBuilder.loadTexts:
    csrlGlobalRateLimiterConfigured.setUnits("packets per second")
if mibBuilder.loadTexts:
    csrlGlobalRateLimiterConfigured.setDescription("This object specifies the global rate limit configured for this rate limiter class. The global rate limit for this class is applied to every entity which does not have its local rate limit of same class configured, the value of the corresponding csrlLocalRateLimiterConfigured is -2. A value of -1 indicates that the global rate limit for this rate limiter class is disabled. A value of 0 indicates that the system does not allow any packets for this rate limiter class to go through the supervisor.")
_CsrlGlobalRateLimiterAllowed_Type = Counter64
_CsrlGlobalRateLimiterAllowed_Object = MibTableColumn
csrlGlobalRateLimiterAllowed = _CsrlGlobalRateLimiterAllowed_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 773, 1, 2, 1, 1, 2),
    _CsrlGlobalRateLimiterAllowed_Type()
)
csrlGlobalRateLimiterAllowed.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csrlGlobalRateLimiterAllowed.setStatus("current")
if mibBuilder.loadTexts:
    csrlGlobalRateLimiterAllowed.setUnits("packets")
if mibBuilder.loadTexts:
    csrlGlobalRateLimiterAllowed.setDescription("This object indicates the number of packets allowed globally for this rate limiter class. When the value of csrlGlobalRateLimiterConfigured is -1, the value of this object is always 0.")
_CsrlGlobalRateLimiterDropped_Type = Counter64
_CsrlGlobalRateLimiterDropped_Object = MibTableColumn
csrlGlobalRateLimiterDropped = _CsrlGlobalRateLimiterDropped_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 773, 1, 2, 1, 1, 3),
    _CsrlGlobalRateLimiterDropped_Type()
)
csrlGlobalRateLimiterDropped.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csrlGlobalRateLimiterDropped.setStatus("current")
if mibBuilder.loadTexts:
    csrlGlobalRateLimiterDropped.setUnits("packets")
if mibBuilder.loadTexts:
    csrlGlobalRateLimiterDropped.setDescription("This object indicates the number of packets which have been dropped globally for this rate limiter class. When the value of csrlGlobalRateLimiterConfigured is -1, the value of this object is always 0.")
_CsrlGlobalRateLimiterTotal_Type = Counter64
_CsrlGlobalRateLimiterTotal_Object = MibTableColumn
csrlGlobalRateLimiterTotal = _CsrlGlobalRateLimiterTotal_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 773, 1, 2, 1, 1, 4),
    _CsrlGlobalRateLimiterTotal_Type()
)
csrlGlobalRateLimiterTotal.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csrlGlobalRateLimiterTotal.setStatus("current")
if mibBuilder.loadTexts:
    csrlGlobalRateLimiterTotal.setUnits("packets")
if mibBuilder.loadTexts:
    csrlGlobalRateLimiterTotal.setDescription("This object indicates the total number of packets have been processed globally for this rate limiter class. When the value of csrlGlobalRateLimiterConfigured is -1, the value of this object is always 0.")
_CsrlLocalRateLimiter_ObjectIdentity = ObjectIdentity
csrlLocalRateLimiter = _CsrlLocalRateLimiter_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 773, 1, 3)
)
_CsrlLocalRateLimiterTable_Object = MibTable
csrlLocalRateLimiterTable = _CsrlLocalRateLimiterTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 773, 1, 3, 1)
)
if mibBuilder.loadTexts:
    csrlLocalRateLimiterTable.setStatus("current")
if mibBuilder.loadTexts:
    csrlLocalRateLimiterTable.setDescription("A table containing local rate limiter configuration and statistics for a specific entity. For Example: A module on the device. A set of rate limiter class entries are added to this table when a rate limiter capable entity comes online. The same set of entries are deleted from this table when the entity goes offline.")
_CsrlLocalRateLimiterEntry_Object = MibTableRow
csrlLocalRateLimiterEntry = _CsrlLocalRateLimiterEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 773, 1, 3, 1, 1)
)
csrlLocalRateLimiterEntry.setIndexNames(
    (0, "ENTITY-MIB", "entPhysicalIndex"),
    (0, "CISCO-SWITCH-RATE-LIMITER-MIB", "csrlRateLimiterClassId"),
)
if mibBuilder.loadTexts:
    csrlLocalRateLimiterEntry.setStatus("current")
if mibBuilder.loadTexts:
    csrlLocalRateLimiterEntry.setDescription("A conceptual row containing the local rate limiter management information for a particular rate limiter capable entity.")


class _CsrlLocalRateLimiterConfigured_Type(Integer32):
    """Custom type csrlLocalRateLimiterConfigured based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(-2, -2),
        ValueRangeConstraint(-1, -1),
        ValueRangeConstraint(0, 2147483647),
    )


_CsrlLocalRateLimiterConfigured_Type.__name__ = "Integer32"
_CsrlLocalRateLimiterConfigured_Object = MibTableColumn
csrlLocalRateLimiterConfigured = _CsrlLocalRateLimiterConfigured_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 773, 1, 3, 1, 1, 1),
    _CsrlLocalRateLimiterConfigured_Type()
)
csrlLocalRateLimiterConfigured.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    csrlLocalRateLimiterConfigured.setStatus("current")
if mibBuilder.loadTexts:
    csrlLocalRateLimiterConfigured.setUnits("packets per second")
if mibBuilder.loadTexts:
    csrlLocalRateLimiterConfigured.setDescription("This object specifies the local rate limit configured for this rate limiter class on this entity. A value of -2 indicates that the entity does not have local rate limiter configured, and will pick up the configuration from csrlGlobalRateLimiterConfigured. A value of -1 indicates that this rate limiter class is disabled locally for this entity. A value of 0 indicates that the rate limiter does not allow any packets from this entity for this rate limiter class to go through the supervisor.")
_CsrlLocalRateLimiterAllowed_Type = Counter64
_CsrlLocalRateLimiterAllowed_Object = MibTableColumn
csrlLocalRateLimiterAllowed = _CsrlLocalRateLimiterAllowed_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 773, 1, 3, 1, 1, 2),
    _CsrlLocalRateLimiterAllowed_Type()
)
csrlLocalRateLimiterAllowed.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csrlLocalRateLimiterAllowed.setStatus("current")
if mibBuilder.loadTexts:
    csrlLocalRateLimiterAllowed.setUnits("packets")
if mibBuilder.loadTexts:
    csrlLocalRateLimiterAllowed.setDescription("This object indicates the number of packets allowed on this entity for this rate limiter class. When the value of csrlLocalRateLimiterConfigured is -1, the value of this object is always 0.")
_CsrlLocalRateLimiterDropped_Type = Counter64
_CsrlLocalRateLimiterDropped_Object = MibTableColumn
csrlLocalRateLimiterDropped = _CsrlLocalRateLimiterDropped_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 773, 1, 3, 1, 1, 3),
    _CsrlLocalRateLimiterDropped_Type()
)
csrlLocalRateLimiterDropped.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csrlLocalRateLimiterDropped.setStatus("current")
if mibBuilder.loadTexts:
    csrlLocalRateLimiterDropped.setUnits("packets")
if mibBuilder.loadTexts:
    csrlLocalRateLimiterDropped.setDescription("This object indicates the number of packets dropped on this entity for this rate limiter class. When the value of csrlLocalRateLimiterConfigured is -1, the value of this object is always 0.")
_CsrlLocalRateLimiterTotal_Type = Counter64
_CsrlLocalRateLimiterTotal_Object = MibTableColumn
csrlLocalRateLimiterTotal = _CsrlLocalRateLimiterTotal_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 773, 1, 3, 1, 1, 4),
    _CsrlLocalRateLimiterTotal_Type()
)
csrlLocalRateLimiterTotal.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csrlLocalRateLimiterTotal.setStatus("current")
if mibBuilder.loadTexts:
    csrlLocalRateLimiterTotal.setUnits("packets")
if mibBuilder.loadTexts:
    csrlLocalRateLimiterTotal.setDescription("This object indicates the number of packets processed on this entity for this rate limiter class. When the value of csrlLocalRateLimiterConfigured is -1, the value of this object is always 0.")
_CiscoSwitchRateLimiterMIBConform_ObjectIdentity = ObjectIdentity
ciscoSwitchRateLimiterMIBConform = _CiscoSwitchRateLimiterMIBConform_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 773, 2)
)
_CsrlMIBCompliances_ObjectIdentity = ObjectIdentity
csrlMIBCompliances = _CsrlMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 773, 2, 1)
)
_CsrlMIBGroups_ObjectIdentity = ObjectIdentity
csrlMIBGroups = _CsrlMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 773, 2, 2)
)

# Managed Objects groups

csrlRateLimiterClassGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 773, 2, 2, 1)
)
csrlRateLimiterClassGroup.setObjects(
    ("CISCO-SWITCH-RATE-LIMITER-MIB", "csrlRateLimiterClassDescr")
)
if mibBuilder.loadTexts:
    csrlRateLimiterClassGroup.setStatus("current")
if mibBuilder.loadTexts:
    csrlRateLimiterClassGroup.setDescription("A collection of objects providing Rate Limiter Class information.")

csrlGlobalRateLimiterGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 773, 2, 2, 2)
)
csrlGlobalRateLimiterGroup.setObjects(
      *(("CISCO-SWITCH-RATE-LIMITER-MIB", "csrlGlobalRateLimiterConfigured"),
        ("CISCO-SWITCH-RATE-LIMITER-MIB", "csrlGlobalRateLimiterAllowed"),
        ("CISCO-SWITCH-RATE-LIMITER-MIB", "csrlGlobalRateLimiterDropped"),
        ("CISCO-SWITCH-RATE-LIMITER-MIB", "csrlGlobalRateLimiterTotal"))
)
if mibBuilder.loadTexts:
    csrlGlobalRateLimiterGroup.setStatus("current")
if mibBuilder.loadTexts:
    csrlGlobalRateLimiterGroup.setDescription("A collection of objects providing global rate limiter information.")

csrlLocalRateLimiterGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 773, 2, 2, 3)
)
csrlLocalRateLimiterGroup.setObjects(
      *(("CISCO-SWITCH-RATE-LIMITER-MIB", "csrlLocalRateLimiterConfigured"),
        ("CISCO-SWITCH-RATE-LIMITER-MIB", "csrlLocalRateLimiterAllowed"),
        ("CISCO-SWITCH-RATE-LIMITER-MIB", "csrlLocalRateLimiterDropped"),
        ("CISCO-SWITCH-RATE-LIMITER-MIB", "csrlLocalRateLimiterTotal"))
)
if mibBuilder.loadTexts:
    csrlLocalRateLimiterGroup.setStatus("current")
if mibBuilder.loadTexts:
    csrlLocalRateLimiterGroup.setDescription("A collection of objects providing local rate limiter information.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

csrlMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 773, 2, 1, 1)
)
csrlMIBCompliance.setObjects(
      *(("CISCO-SWITCH-RATE-LIMITER-MIB", "csrlRateLimiterClassGroup"),
        ("CISCO-SWITCH-RATE-LIMITER-MIB", "csrlGlobalRateLimiterGroup"),
        ("CISCO-SWITCH-RATE-LIMITER-MIB", "csrlLocalRateLimiterGroup"))
)
if mibBuilder.loadTexts:
    csrlMIBCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    csrlMIBCompliance.setDescription("The compliance statement for CISCO-SWITCH-RATE-LIMITER-MIB.my.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-SWITCH-RATE-LIMITER-MIB",
    **{"ciscoSwitchRateLimiterMIB": ciscoSwitchRateLimiterMIB,
       "ciscoSwitchRateLimiterMIBNotifs": ciscoSwitchRateLimiterMIBNotifs,
       "ciscoSwitchRateLimiterMIBObjects": ciscoSwitchRateLimiterMIBObjects,
       "csrlRateLimiterInfo": csrlRateLimiterInfo,
       "csrlRateLimiterClassTable": csrlRateLimiterClassTable,
       "csrlRateLimiterClassEntry": csrlRateLimiterClassEntry,
       "csrlRateLimiterClassId": csrlRateLimiterClassId,
       "csrlRateLimiterClassDescr": csrlRateLimiterClassDescr,
       "csrlGlobalRateLimiter": csrlGlobalRateLimiter,
       "csrlGlobalRateLimiterTable": csrlGlobalRateLimiterTable,
       "csrlGlobalRateLimiterEntry": csrlGlobalRateLimiterEntry,
       "csrlGlobalRateLimiterConfigured": csrlGlobalRateLimiterConfigured,
       "csrlGlobalRateLimiterAllowed": csrlGlobalRateLimiterAllowed,
       "csrlGlobalRateLimiterDropped": csrlGlobalRateLimiterDropped,
       "csrlGlobalRateLimiterTotal": csrlGlobalRateLimiterTotal,
       "csrlLocalRateLimiter": csrlLocalRateLimiter,
       "csrlLocalRateLimiterTable": csrlLocalRateLimiterTable,
       "csrlLocalRateLimiterEntry": csrlLocalRateLimiterEntry,
       "csrlLocalRateLimiterConfigured": csrlLocalRateLimiterConfigured,
       "csrlLocalRateLimiterAllowed": csrlLocalRateLimiterAllowed,
       "csrlLocalRateLimiterDropped": csrlLocalRateLimiterDropped,
       "csrlLocalRateLimiterTotal": csrlLocalRateLimiterTotal,
       "ciscoSwitchRateLimiterMIBConform": ciscoSwitchRateLimiterMIBConform,
       "csrlMIBCompliances": csrlMIBCompliances,
       "csrlMIBCompliance": csrlMIBCompliance,
       "csrlMIBGroups": csrlMIBGroups,
       "csrlRateLimiterClassGroup": csrlRateLimiterClassGroup,
       "csrlGlobalRateLimiterGroup": csrlGlobalRateLimiterGroup,
       "csrlLocalRateLimiterGroup": csrlLocalRateLimiterGroup}
)
