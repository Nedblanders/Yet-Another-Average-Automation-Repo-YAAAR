# SNMP MIB module (CISCO-BITS-CLOCK-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-BITS-CLOCK-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:07:11 2026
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

(entPhysicalDescr,
 entPhysicalIndex) = mibBuilder.importSymbols(
    "ENTITY-MIB",
    "entPhysicalDescr",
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
 TextualConvention,
 TimeStamp,
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "TextualConvention",
    "TimeStamp",
    "TruthValue")


# MODULE-IDENTITY

ciscoBitsClockMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 459)
)
if mibBuilder.loadTexts:
    ciscoBitsClockMIB.setRevisions(
        ("2005-01-21 00:00",)
    )
if mibBuilder.loadTexts:
    ciscoBitsClockMIB.setLastUpdated("200501210000Z")
if mibBuilder.loadTexts:
    ciscoBitsClockMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoBitsClockMIB.setContactInfo(" Cisco Systems, Inc Customer Service Postal: 170 W. Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-snmp@cisco.com")
if mibBuilder.loadTexts:
    ciscoBitsClockMIB.setDescription("This MIB provides information on Building Integrated Timing Supply(BITS) clocking sources and modes of operations. It is used to generate notifications to indicate when clocking sources change roles or become unavailable. GR-1233CORE sections 8.1.2 Major Alarms and 8.1.3 Critical Alarms")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_CiscoBitsClockMIBNotifs_ObjectIdentity = ObjectIdentity
ciscoBitsClockMIBNotifs = _CiscoBitsClockMIBNotifs_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 459, 0)
)
_CiscoBitsClockMIBObjects_ObjectIdentity = ObjectIdentity
ciscoBitsClockMIBObjects = _CiscoBitsClockMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 459, 1)
)
_CBitsClkSourceTable_Object = MibTable
cBitsClkSourceTable = _CBitsClkSourceTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 459, 1, 1)
)
if mibBuilder.loadTexts:
    cBitsClkSourceTable.setStatus("current")
if mibBuilder.loadTexts:
    cBitsClkSourceTable.setDescription("This table contains one row per clock source and is a sparse augmentation of the entPhysicalTable. This table provides additional information for each entry of the entPhysicalTable that acts as clock source.")
_CBitsClkSourceEntry_Object = MibTableRow
cBitsClkSourceEntry = _CBitsClkSourceEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 459, 1, 1, 1)
)
cBitsClkSourceEntry.setIndexNames(
    (0, "ENTITY-MIB", "entPhysicalIndex"),
)
if mibBuilder.loadTexts:
    cBitsClkSourceEntry.setStatus("current")
if mibBuilder.loadTexts:
    cBitsClkSourceEntry.setDescription("Information about a particular clock source.")


class _CBitsClkSourceRoleAdmin_Type(Integer32):
    """Custom type cBitsClkSourceRoleAdmin based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("primary", 1),
          ("secondary", 2),
          ("tertiary", 3))
    )


_CBitsClkSourceRoleAdmin_Type.__name__ = "Integer32"
_CBitsClkSourceRoleAdmin_Object = MibTableColumn
cBitsClkSourceRoleAdmin = _CBitsClkSourceRoleAdmin_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 459, 1, 1, 1, 1),
    _CBitsClkSourceRoleAdmin_Type()
)
cBitsClkSourceRoleAdmin.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cBitsClkSourceRoleAdmin.setStatus("current")
if mibBuilder.loadTexts:
    cBitsClkSourceRoleAdmin.setDescription("Indicates the role of this clock source as defined by system administrator. ")


class _CBitsClkSourceRoleCurrent_Type(Integer32):
    """Custom type cBitsClkSourceRoleCurrent based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(0,
              1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("unavailable", 0),
          ("primary", 1),
          ("secondary", 2),
          ("tertiary", 3))
    )


_CBitsClkSourceRoleCurrent_Type.__name__ = "Integer32"
_CBitsClkSourceRoleCurrent_Object = MibTableColumn
cBitsClkSourceRoleCurrent = _CBitsClkSourceRoleCurrent_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 459, 1, 1, 1, 2),
    _CBitsClkSourceRoleCurrent_Type()
)
cBitsClkSourceRoleCurrent.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cBitsClkSourceRoleCurrent.setStatus("current")
if mibBuilder.loadTexts:
    cBitsClkSourceRoleCurrent.setDescription("The current role of BITS clock source. Also, indicates when clock source is unavailable. The 'unavailable' value indicates that the external source of clock signal has failed and indicates that this entry can not serve as clock source.")
_CBitsClkSourceTimestamp_Type = TimeStamp
_CBitsClkSourceTimestamp_Object = MibTableColumn
cBitsClkSourceTimestamp = _CBitsClkSourceTimestamp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 459, 1, 1, 1, 3),
    _CBitsClkSourceTimestamp_Type()
)
cBitsClkSourceTimestamp.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cBitsClkSourceTimestamp.setStatus("current")
if mibBuilder.loadTexts:
    cBitsClkSourceTimestamp.setDescription("Timestamp used it indicate when this clock source entered the current role defined by cBitsClkSourceRoleCurrent object")
_CBitsClkSourceActiveSeconds_Type = Counter32
_CBitsClkSourceActiveSeconds_Object = MibTableColumn
cBitsClkSourceActiveSeconds = _CBitsClkSourceActiveSeconds_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 459, 1, 1, 1, 4),
    _CBitsClkSourceActiveSeconds_Type()
)
cBitsClkSourceActiveSeconds.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cBitsClkSourceActiveSeconds.setStatus("current")
if mibBuilder.loadTexts:
    cBitsClkSourceActiveSeconds.setUnits("seconds")
if mibBuilder.loadTexts:
    cBitsClkSourceActiveSeconds.setDescription("The total number of seconds that this clock source was active and able to serve role as specified as cBitsClkSourceRoleCurrent object.")
_CBitsClkSourceInactiveSeconds_Type = Counter32
_CBitsClkSourceInactiveSeconds_Object = MibTableColumn
cBitsClkSourceInactiveSeconds = _CBitsClkSourceInactiveSeconds_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 459, 1, 1, 1, 5),
    _CBitsClkSourceInactiveSeconds_Type()
)
cBitsClkSourceInactiveSeconds.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cBitsClkSourceInactiveSeconds.setStatus("current")
if mibBuilder.loadTexts:
    cBitsClkSourceInactiveSeconds.setUnits("seconds")
if mibBuilder.loadTexts:
    cBitsClkSourceInactiveSeconds.setDescription("The total number of seconds that this clock source was inactive and unable to serve role as specified as cBitsClkSourceRoleCurrent object.")
_CBitsClkSourceDescription_Type = SnmpAdminString
_CBitsClkSourceDescription_Object = MibTableColumn
cBitsClkSourceDescription = _CBitsClkSourceDescription_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 459, 1, 1, 1, 6),
    _CBitsClkSourceDescription_Type()
)
cBitsClkSourceDescription.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cBitsClkSourceDescription.setStatus("current")
if mibBuilder.loadTexts:
    cBitsClkSourceDescription.setDescription("This will provide description in addition to entPhysicalDescr or ifDescr(if available) for the clock source.")


class _CBitsClkNotifEnabled_Type(TruthValue):
    """Custom type cBitsClkNotifEnabled based on TruthValue"""
    defaultValue = 2


_CBitsClkNotifEnabled_Type.__name__ = "TruthValue"
_CBitsClkNotifEnabled_Object = MibScalar
cBitsClkNotifEnabled = _CBitsClkNotifEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 459, 1, 2),
    _CBitsClkNotifEnabled_Type()
)
cBitsClkNotifEnabled.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cBitsClkNotifEnabled.setStatus("current")
if mibBuilder.loadTexts:
    cBitsClkNotifEnabled.setDescription("The BITS clocking notification truth value. 'true' Indicates that all notification contained within this MIB are to be generated. 'false' Indicates that all notification contained within this MIB are disabled.")
_CiscoBitsClockMIBConform_ObjectIdentity = ObjectIdentity
ciscoBitsClockMIBConform = _CiscoBitsClockMIBConform_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 459, 2)
)
_CiscoBitsClockMIBCompliances_ObjectIdentity = ObjectIdentity
ciscoBitsClockMIBCompliances = _CiscoBitsClockMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 459, 2, 1)
)
_CiscoBitsClockMIBGroups_ObjectIdentity = ObjectIdentity
ciscoBitsClockMIBGroups = _CiscoBitsClockMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 459, 2, 2)
)

# Managed Objects groups

ciscoBitsClockSourceGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 459, 2, 2, 1)
)
ciscoBitsClockSourceGroup.setObjects(
      *(("CISCO-BITS-CLOCK-MIB", "cBitsClkSourceRoleAdmin"),
        ("CISCO-BITS-CLOCK-MIB", "cBitsClkSourceRoleCurrent"),
        ("CISCO-BITS-CLOCK-MIB", "cBitsClkSourceTimestamp"),
        ("CISCO-BITS-CLOCK-MIB", "cBitsClkSourceActiveSeconds"),
        ("CISCO-BITS-CLOCK-MIB", "cBitsClkSourceInactiveSeconds"),
        ("CISCO-BITS-CLOCK-MIB", "cBitsClkSourceDescription"),
        ("CISCO-BITS-CLOCK-MIB", "cBitsClkNotifEnabled"))
)
if mibBuilder.loadTexts:
    ciscoBitsClockSourceGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoBitsClockSourceGroup.setDescription("BITS Clock Source Object Group")


# Notification objects

ciscoBitsClockSource = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 459, 0, 1)
)
ciscoBitsClockSource.setObjects(
      *(("ENTITY-MIB", "entPhysicalDescr"),
        ("CISCO-BITS-CLOCK-MIB", "cBitsClkSourceDescription"),
        ("CISCO-BITS-CLOCK-MIB", "cBitsClkSourceRoleAdmin"),
        ("CISCO-BITS-CLOCK-MIB", "cBitsClkSourceRoleCurrent"))
)
if mibBuilder.loadTexts:
    ciscoBitsClockSource.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoBitsClockSource.setDescription("Indicates the clock source has switch roles as clock source as indicated by cBitsClkSourceRoleCurrent")

ciscoBitsClockFreerun = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 459, 0, 2)
)
ciscoBitsClockFreerun.setObjects(
    ("ENTITY-MIB", "entPhysicalDescr")
)
if mibBuilder.loadTexts:
    ciscoBitsClockFreerun.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoBitsClockFreerun.setDescription("An external clock source is unavailable. The internal clock will operate in freerun mode using appropiate local oscillator. Therefore, it does not provide synchronous clocking. This is the least stable of all operating modes.")

ciscoBitsClockHoldover = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 459, 0, 3)
)
ciscoBitsClockHoldover.setObjects(
    ("ENTITY-MIB", "entPhysicalDescr")
)
if mibBuilder.loadTexts:
    ciscoBitsClockHoldover.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoBitsClockHoldover.setDescription("An external clock source is unavailable. The internal clock will operate in holdover mode. The network clock module has stored information about the incoming clock signal, it can faithfully reproduce the lost signal while in holdover mode until a switchover to another clock source occurs.")


# Notifications groups

ciscoBitsClockNotifGroup = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 459, 2, 2, 2)
)
ciscoBitsClockNotifGroup.setObjects(
      *(("CISCO-BITS-CLOCK-MIB", "ciscoBitsClockSource"),
        ("CISCO-BITS-CLOCK-MIB", "ciscoBitsClockFreerun"),
        ("CISCO-BITS-CLOCK-MIB", "ciscoBitsClockHoldover"))
)
if mibBuilder.loadTexts:
    ciscoBitsClockNotifGroup.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoBitsClockNotifGroup.setDescription("BITS Clock Source Notifications Group")


# Agent capabilities


# Module compliance

ciscoBitsClockMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 459, 2, 1, 1)
)
ciscoBitsClockMIBCompliance.setObjects(
      *(("CISCO-BITS-CLOCK-MIB", "ciscoBitsClockSourceGroup"),
        ("CISCO-BITS-CLOCK-MIB", "ciscoBitsClockNotifGroup"))
)
if mibBuilder.loadTexts:
    ciscoBitsClockMIBCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoBitsClockMIBCompliance.setDescription("The compliance statement for entities which implement the CISCO-BITS-CLOCK-MIB.my MIB")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-BITS-CLOCK-MIB",
    **{"ciscoBitsClockMIB": ciscoBitsClockMIB,
       "ciscoBitsClockMIBNotifs": ciscoBitsClockMIBNotifs,
       "ciscoBitsClockSource": ciscoBitsClockSource,
       "ciscoBitsClockFreerun": ciscoBitsClockFreerun,
       "ciscoBitsClockHoldover": ciscoBitsClockHoldover,
       "ciscoBitsClockMIBObjects": ciscoBitsClockMIBObjects,
       "cBitsClkSourceTable": cBitsClkSourceTable,
       "cBitsClkSourceEntry": cBitsClkSourceEntry,
       "cBitsClkSourceRoleAdmin": cBitsClkSourceRoleAdmin,
       "cBitsClkSourceRoleCurrent": cBitsClkSourceRoleCurrent,
       "cBitsClkSourceTimestamp": cBitsClkSourceTimestamp,
       "cBitsClkSourceActiveSeconds": cBitsClkSourceActiveSeconds,
       "cBitsClkSourceInactiveSeconds": cBitsClkSourceInactiveSeconds,
       "cBitsClkSourceDescription": cBitsClkSourceDescription,
       "cBitsClkNotifEnabled": cBitsClkNotifEnabled,
       "ciscoBitsClockMIBConform": ciscoBitsClockMIBConform,
       "ciscoBitsClockMIBCompliances": ciscoBitsClockMIBCompliances,
       "ciscoBitsClockMIBCompliance": ciscoBitsClockMIBCompliance,
       "ciscoBitsClockMIBGroups": ciscoBitsClockMIBGroups,
       "ciscoBitsClockSourceGroup": ciscoBitsClockSourceGroup,
       "ciscoBitsClockNotifGroup": ciscoBitsClockNotifGroup}
)
