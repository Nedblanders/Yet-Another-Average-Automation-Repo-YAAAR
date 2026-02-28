# SNMP MIB module (ALTIGA-DNS-STATS-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\ALTIGA-DNS-STATS-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:03:40 2026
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

(alDnsMibModule,) = mibBuilder.importSymbols(
    "ALTIGA-GLOBAL-REG",
    "alDnsMibModule")

(alDnsGroup,
 alStatsDns) = mibBuilder.importSymbols(
    "ALTIGA-MIB",
    "alDnsGroup",
    "alStatsDns")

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

altigaDnsStatsMibModule = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 3076, 1, 1, 23, 2)
)
if mibBuilder.loadTexts:
    altigaDnsStatsMibModule.setRevisions(
        ("2002-09-05 13:00",
         "2002-07-10 00:00")
    )
if mibBuilder.loadTexts:
    altigaDnsStatsMibModule.setLastUpdated("200209051300Z")
if mibBuilder.loadTexts:
    altigaDnsStatsMibModule.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    altigaDnsStatsMibModule.setContactInfo("Cisco Systems 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-cvpn3000@cisco.com")
if mibBuilder.loadTexts:
    altigaDnsStatsMibModule.setDescription("The Altiga DNS Statistics MIB models counters and objects that are of management interest for DNS. Acronyms The following acronyms are used in this document: DNS: Domain Name Service MIB: Management Information Base ")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_AltigaDnsStatsMibConformance_ObjectIdentity = ObjectIdentity
altigaDnsStatsMibConformance = _AltigaDnsStatsMibConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 3076, 1, 1, 23, 2, 1)
)
_AltigaDnsStatsMibCompliances_ObjectIdentity = ObjectIdentity
altigaDnsStatsMibCompliances = _AltigaDnsStatsMibCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 3076, 1, 1, 23, 2, 1, 1)
)
_AlStatsDnsResolverGlobal_ObjectIdentity = ObjectIdentity
alStatsDnsResolverGlobal = _AlStatsDnsResolverGlobal_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 2, 18, 1)
)
_AlDnsStatsAttemptedQueries_Type = Gauge32
_AlDnsStatsAttemptedQueries_Object = MibScalar
alDnsStatsAttemptedQueries = _AlDnsStatsAttemptedQueries_Object(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 2, 18, 1, 1),
    _AlDnsStatsAttemptedQueries_Type()
)
alDnsStatsAttemptedQueries.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    alDnsStatsAttemptedQueries.setStatus("current")
if mibBuilder.loadTexts:
    alDnsStatsAttemptedQueries.setDescription("The number of DNS queries that were attempted.")
_AlDnsStatsSuccessfulResponses_Type = Gauge32
_AlDnsStatsSuccessfulResponses_Object = MibScalar
alDnsStatsSuccessfulResponses = _AlDnsStatsSuccessfulResponses_Object(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 2, 18, 1, 2),
    _AlDnsStatsSuccessfulResponses_Type()
)
alDnsStatsSuccessfulResponses.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    alDnsStatsSuccessfulResponses.setStatus("current")
if mibBuilder.loadTexts:
    alDnsStatsSuccessfulResponses.setDescription("The number of queries that were successfully resolved.")
_AlDnsStatsTimeoutFailures_Type = Gauge32
_AlDnsStatsTimeoutFailures_Object = MibScalar
alDnsStatsTimeoutFailures = _AlDnsStatsTimeoutFailures_Object(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 2, 18, 1, 3),
    _AlDnsStatsTimeoutFailures_Type()
)
alDnsStatsTimeoutFailures.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    alDnsStatsTimeoutFailures.setStatus("current")
if mibBuilder.loadTexts:
    alDnsStatsTimeoutFailures.setDescription("The number of failures because there was no response from the server.")
_AlDnsStatsUnreachableServerFailures_Type = Gauge32
_AlDnsStatsUnreachableServerFailures_Object = MibScalar
alDnsStatsUnreachableServerFailures = _AlDnsStatsUnreachableServerFailures_Object(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 2, 18, 1, 4),
    _AlDnsStatsUnreachableServerFailures_Type()
)
alDnsStatsUnreachableServerFailures.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    alDnsStatsUnreachableServerFailures.setStatus("current")
if mibBuilder.loadTexts:
    alDnsStatsUnreachableServerFailures.setDescription("The number of failures because the address of the server is not reachable according to the Concentrator's routing table.")
_AlDnsStatsMiscFailures_Type = Gauge32
_AlDnsStatsMiscFailures_Object = MibScalar
alDnsStatsMiscFailures = _AlDnsStatsMiscFailures_Object(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 2, 18, 1, 5),
    _AlDnsStatsMiscFailures_Type()
)
alDnsStatsMiscFailures.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    alDnsStatsMiscFailures.setStatus("current")
if mibBuilder.loadTexts:
    alDnsStatsMiscFailures.setDescription("The number of failures for an unspecified reason.")

# Managed Objects groups

altigaDnsStatsGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 1, 1, 18, 2)
)
altigaDnsStatsGroup.setObjects(
      *(("ALTIGA-DNS-STATS-MIB", "alDnsStatsAttemptedQueries"),
        ("ALTIGA-DNS-STATS-MIB", "alDnsStatsSuccessfulResponses"),
        ("ALTIGA-DNS-STATS-MIB", "alDnsStatsTimeoutFailures"),
        ("ALTIGA-DNS-STATS-MIB", "alDnsStatsUnreachableServerFailures"),
        ("ALTIGA-DNS-STATS-MIB", "alDnsStatsMiscFailures"))
)
if mibBuilder.loadTexts:
    altigaDnsStatsGroup.setStatus("current")
if mibBuilder.loadTexts:
    altigaDnsStatsGroup.setDescription("The objects for the DNS resolver module statistics.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

altigaDnsStatsMibCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 3076, 1, 1, 23, 2, 1, 1, 1)
)
altigaDnsStatsMibCompliance.setObjects(
    ("ALTIGA-DNS-STATS-MIB", "altigaDnsStatsGroup")
)
if mibBuilder.loadTexts:
    altigaDnsStatsMibCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    altigaDnsStatsMibCompliance.setDescription("The compliance statement for agents which implement the Altiga DNS Statistics MIB.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "ALTIGA-DNS-STATS-MIB",
    **{"altigaDnsStatsMibModule": altigaDnsStatsMibModule,
       "altigaDnsStatsMibConformance": altigaDnsStatsMibConformance,
       "altigaDnsStatsMibCompliances": altigaDnsStatsMibCompliances,
       "altigaDnsStatsMibCompliance": altigaDnsStatsMibCompliance,
       "altigaDnsStatsGroup": altigaDnsStatsGroup,
       "alStatsDnsResolverGlobal": alStatsDnsResolverGlobal,
       "alDnsStatsAttemptedQueries": alDnsStatsAttemptedQueries,
       "alDnsStatsSuccessfulResponses": alDnsStatsSuccessfulResponses,
       "alDnsStatsTimeoutFailures": alDnsStatsTimeoutFailures,
       "alDnsStatsUnreachableServerFailures": alDnsStatsUnreachableServerFailures,
       "alDnsStatsMiscFailures": alDnsStatsMiscFailures}
)
