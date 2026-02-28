# SNMP MIB module (ALTIGA-GENERAL-STATS-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\ALTIGA-GENERAL-STATS-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:03:45 2026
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

(alGeneralMibModule,) = mibBuilder.importSymbols(
    "ALTIGA-GLOBAL-REG",
    "alGeneralMibModule")

(alGeneralGroup,
 alStatsGeneral) = mibBuilder.importSymbols(
    "ALTIGA-MIB",
    "alGeneralGroup",
    "alStatsGeneral")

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

altigaGeneralStatsMibModule = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 3076, 1, 1, 30, 2)
)
if mibBuilder.loadTexts:
    altigaGeneralStatsMibModule.setRevisions(
        ("2002-09-11 13:00",
         "2002-07-10 00:00")
    )
if mibBuilder.loadTexts:
    altigaGeneralStatsMibModule.setLastUpdated("200209111300Z")
if mibBuilder.loadTexts:
    altigaGeneralStatsMibModule.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    altigaGeneralStatsMibModule.setContactInfo("Cisco Systems 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-cvpn3000@cisco.com")
if mibBuilder.loadTexts:
    altigaGeneralStatsMibModule.setDescription("The Altiga General Statistics MIB models counters and objects that are of management interest. Acronyms The following acronyms are used in this document: AVP: Attribute/Value Pair CLID: Calling Line ID DNIS: Dialed Number Identification Service L2TP: Layer 2 Tunnel Protocol LAC: L2TP Access Concentrator LNS: L2TP Network Server RWS: Receive Window Size ")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_AltigaGeneralStatsMibConformance_ObjectIdentity = ObjectIdentity
altigaGeneralStatsMibConformance = _AltigaGeneralStatsMibConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 3076, 1, 1, 30, 2, 1)
)
_AltigaGeneralStatsMibCompliances_ObjectIdentity = ObjectIdentity
altigaGeneralStatsMibCompliances = _AltigaGeneralStatsMibCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 3076, 1, 1, 30, 2, 1, 1)
)
_AlStatsGeneralGlobal_ObjectIdentity = ObjectIdentity
alStatsGeneralGlobal = _AlStatsGeneralGlobal_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 2, 25, 1)
)
_AlGeneralTime_Type = Counter32
_AlGeneralTime_Object = MibScalar
alGeneralTime = _AlGeneralTime_Object(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 2, 25, 1, 1),
    _AlGeneralTime_Type()
)
alGeneralTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    alGeneralTime.setStatus("current")
if mibBuilder.loadTexts:
    alGeneralTime.setDescription("The current time on the box, represented as a time_t. In 1.2, this was the box's local time. After 1.2, it was corrected to represent UTC (which is what it is supposed to be). So all boxes should have this be the same value +/- a few seconds.")


class _AlGeneralGaugeCpuUtil_Type(Gauge32):
    """Custom type alGeneralGaugeCpuUtil based on Gauge32"""
    subtypeSpec = Gauge32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 100),
    )


_AlGeneralGaugeCpuUtil_Type.__name__ = "Gauge32"
_AlGeneralGaugeCpuUtil_Object = MibScalar
alGeneralGaugeCpuUtil = _AlGeneralGaugeCpuUtil_Object(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 2, 25, 1, 2),
    _AlGeneralGaugeCpuUtil_Type()
)
alGeneralGaugeCpuUtil.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    alGeneralGaugeCpuUtil.setStatus("current")
if mibBuilder.loadTexts:
    alGeneralGaugeCpuUtil.setDescription("The value of the CPU Utilization gauge which indicates percentage of CPU utilized.")


class _AlGeneralGaugeActiveSessions_Type(Gauge32):
    """Custom type alGeneralGaugeActiveSessions based on Gauge32"""
    subtypeSpec = Gauge32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 100),
    )


_AlGeneralGaugeActiveSessions_Type.__name__ = "Gauge32"
_AlGeneralGaugeActiveSessions_Object = MibScalar
alGeneralGaugeActiveSessions = _AlGeneralGaugeActiveSessions_Object(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 2, 25, 1, 3),
    _AlGeneralGaugeActiveSessions_Type()
)
alGeneralGaugeActiveSessions.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    alGeneralGaugeActiveSessions.setStatus("current")
if mibBuilder.loadTexts:
    alGeneralGaugeActiveSessions.setDescription("The value of the Active Sessions gauge which indicates the percentage of total permitted session that are active.")


class _AlGeneralGaugeThroughput_Type(Gauge32):
    """Custom type alGeneralGaugeThroughput based on Gauge32"""
    subtypeSpec = Gauge32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 100),
    )


_AlGeneralGaugeThroughput_Type.__name__ = "Gauge32"
_AlGeneralGaugeThroughput_Object = MibScalar
alGeneralGaugeThroughput = _AlGeneralGaugeThroughput_Object(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 2, 25, 1, 4),
    _AlGeneralGaugeThroughput_Type()
)
alGeneralGaugeThroughput.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    alGeneralGaugeThroughput.setStatus("current")
if mibBuilder.loadTexts:
    alGeneralGaugeThroughput.setDescription("The value of the Throughput gauge which indicates the percentage of total available throughput in-use.")
_AlGeneralTimeZone_Type = Integer32
_AlGeneralTimeZone_Object = MibScalar
alGeneralTimeZone = _AlGeneralTimeZone_Object(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 2, 25, 1, 5),
    _AlGeneralTimeZone_Type()
)
alGeneralTimeZone.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    alGeneralTimeZone.setStatus("current")
if mibBuilder.loadTexts:
    alGeneralTimeZone.setDescription("The time zone configured on the box. Measured in minutes from UTC. e.g. EST = -300.")

# Managed Objects groups

altigaGeneralStatsGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 1, 1, 25, 2)
)
altigaGeneralStatsGroup.setObjects(
      *(("ALTIGA-GENERAL-STATS-MIB", "alGeneralTime"),
        ("ALTIGA-GENERAL-STATS-MIB", "alGeneralGaugeCpuUtil"),
        ("ALTIGA-GENERAL-STATS-MIB", "alGeneralGaugeActiveSessions"),
        ("ALTIGA-GENERAL-STATS-MIB", "alGeneralGaugeThroughput"),
        ("ALTIGA-GENERAL-STATS-MIB", "alGeneralTimeZone"))
)
if mibBuilder.loadTexts:
    altigaGeneralStatsGroup.setStatus("current")
if mibBuilder.loadTexts:
    altigaGeneralStatsGroup.setDescription("The objects for general information.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

altigaGeneralStatsMibCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 3076, 1, 1, 30, 2, 1, 1, 1)
)
altigaGeneralStatsMibCompliance.setObjects(
    ("ALTIGA-GENERAL-STATS-MIB", "altigaGeneralStatsGroup")
)
if mibBuilder.loadTexts:
    altigaGeneralStatsMibCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    altigaGeneralStatsMibCompliance.setDescription("The compliance statement for agents which implement the Altiga General Statistics MIB.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "ALTIGA-GENERAL-STATS-MIB",
    **{"altigaGeneralStatsMibModule": altigaGeneralStatsMibModule,
       "altigaGeneralStatsMibConformance": altigaGeneralStatsMibConformance,
       "altigaGeneralStatsMibCompliances": altigaGeneralStatsMibCompliances,
       "altigaGeneralStatsMibCompliance": altigaGeneralStatsMibCompliance,
       "altigaGeneralStatsGroup": altigaGeneralStatsGroup,
       "alStatsGeneralGlobal": alStatsGeneralGlobal,
       "alGeneralTime": alGeneralTime,
       "alGeneralGaugeCpuUtil": alGeneralGaugeCpuUtil,
       "alGeneralGaugeActiveSessions": alGeneralGaugeActiveSessions,
       "alGeneralGaugeThroughput": alGeneralGaugeThroughput,
       "alGeneralTimeZone": alGeneralTimeZone}
)
