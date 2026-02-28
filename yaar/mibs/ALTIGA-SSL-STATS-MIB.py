# SNMP MIB module (ALTIGA-SSL-STATS-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\ALTIGA-SSL-STATS-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:04:09 2026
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

(alSslMibModule,) = mibBuilder.importSymbols(
    "ALTIGA-GLOBAL-REG",
    "alSslMibModule")

(alSslGroup,
 alStatsSsl) = mibBuilder.importSymbols(
    "ALTIGA-MIB",
    "alSslGroup",
    "alStatsSsl")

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

altigaSslStatsMibModule = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 3076, 1, 1, 31, 2)
)
if mibBuilder.loadTexts:
    altigaSslStatsMibModule.setRevisions(
        ("2002-09-05 13:00",
         "2002-07-10 00:00")
    )
if mibBuilder.loadTexts:
    altigaSslStatsMibModule.setLastUpdated("200209051300Z")
if mibBuilder.loadTexts:
    altigaSslStatsMibModule.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    altigaSslStatsMibModule.setContactInfo("Cisco Systems 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-cvpn3000@cisco.com")
if mibBuilder.loadTexts:
    altigaSslStatsMibModule.setDescription("The Altiga SSL Statistics MIB models counters and objects that are of management interest for SSL. Acronyms The following acronyms are used in this document: MIB: Management Information Base SSL: Secure Sockets Layer ")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_AltigaSslStatsMibConformance_ObjectIdentity = ObjectIdentity
altigaSslStatsMibConformance = _AltigaSslStatsMibConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 3076, 1, 1, 31, 2, 1)
)
_AltigaSslStatsMibCompliances_ObjectIdentity = ObjectIdentity
altigaSslStatsMibCompliances = _AltigaSslStatsMibCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 3076, 1, 1, 31, 2, 1, 1)
)
_AlStatsSslGlobal_ObjectIdentity = ObjectIdentity
alStatsSslGlobal = _AlStatsSslGlobal_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 2, 26, 1)
)
_AlSslStatsTotalSessions_Type = Counter32
_AlSslStatsTotalSessions_Object = MibScalar
alSslStatsTotalSessions = _AlSslStatsTotalSessions_Object(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 2, 26, 1, 1),
    _AlSslStatsTotalSessions_Type()
)
alSslStatsTotalSessions.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    alSslStatsTotalSessions.setStatus("current")
if mibBuilder.loadTexts:
    alSslStatsTotalSessions.setDescription("The number of total sessions.")
_AlSslStatsActiveSessions_Type = Gauge32
_AlSslStatsActiveSessions_Object = MibScalar
alSslStatsActiveSessions = _AlSslStatsActiveSessions_Object(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 2, 26, 1, 2),
    _AlSslStatsActiveSessions_Type()
)
alSslStatsActiveSessions.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    alSslStatsActiveSessions.setStatus("current")
if mibBuilder.loadTexts:
    alSslStatsActiveSessions.setDescription("The current number of active sessions.")
_AlSslStatsMaxSessions_Type = Gauge32
_AlSslStatsMaxSessions_Object = MibScalar
alSslStatsMaxSessions = _AlSslStatsMaxSessions_Object(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 2, 26, 1, 3),
    _AlSslStatsMaxSessions_Type()
)
alSslStatsMaxSessions.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    alSslStatsMaxSessions.setStatus("current")
if mibBuilder.loadTexts:
    alSslStatsMaxSessions.setDescription("The maximum number current of active sessions at any one time.")
_AlSslStatsPreDecryptOctets_Type = Counter32
_AlSslStatsPreDecryptOctets_Object = MibScalar
alSslStatsPreDecryptOctets = _AlSslStatsPreDecryptOctets_Object(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 2, 26, 1, 4),
    _AlSslStatsPreDecryptOctets_Type()
)
alSslStatsPreDecryptOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    alSslStatsPreDecryptOctets.setStatus("current")
if mibBuilder.loadTexts:
    alSslStatsPreDecryptOctets.setDescription("The number of octets sent to the decryption engine. Includes octets used as part of negotiation.")
_AlSslStatsPostDecryptOctets_Type = Counter32
_AlSslStatsPostDecryptOctets_Object = MibScalar
alSslStatsPostDecryptOctets = _AlSslStatsPostDecryptOctets_Object(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 2, 26, 1, 5),
    _AlSslStatsPostDecryptOctets_Type()
)
alSslStatsPostDecryptOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    alSslStatsPostDecryptOctets.setStatus("current")
if mibBuilder.loadTexts:
    alSslStatsPostDecryptOctets.setDescription("The number of octets received from the decryption engine.")
_AlSslStatsPreEncryptOctets_Type = Counter32
_AlSslStatsPreEncryptOctets_Object = MibScalar
alSslStatsPreEncryptOctets = _AlSslStatsPreEncryptOctets_Object(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 2, 26, 1, 6),
    _AlSslStatsPreEncryptOctets_Type()
)
alSslStatsPreEncryptOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    alSslStatsPreEncryptOctets.setStatus("current")
if mibBuilder.loadTexts:
    alSslStatsPreEncryptOctets.setDescription("The number of octets send to the encryption engine.")
_AlSslStatsPostEncryptOctets_Type = Counter32
_AlSslStatsPostEncryptOctets_Object = MibScalar
alSslStatsPostEncryptOctets = _AlSslStatsPostEncryptOctets_Object(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 2, 26, 1, 7),
    _AlSslStatsPostEncryptOctets_Type()
)
alSslStatsPostEncryptOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    alSslStatsPostEncryptOctets.setStatus("current")
if mibBuilder.loadTexts:
    alSslStatsPostEncryptOctets.setDescription("The number of octets received from the encryption engine. Includes octets used as part of negitiation.")

# Managed Objects groups

altigaSslStatsGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 1, 1, 26, 2)
)
altigaSslStatsGroup.setObjects(
      *(("ALTIGA-SSL-STATS-MIB", "alSslStatsTotalSessions"),
        ("ALTIGA-SSL-STATS-MIB", "alSslStatsActiveSessions"),
        ("ALTIGA-SSL-STATS-MIB", "alSslStatsMaxSessions"),
        ("ALTIGA-SSL-STATS-MIB", "alSslStatsPreDecryptOctets"),
        ("ALTIGA-SSL-STATS-MIB", "alSslStatsPostDecryptOctets"),
        ("ALTIGA-SSL-STATS-MIB", "alSslStatsPreEncryptOctets"),
        ("ALTIGA-SSL-STATS-MIB", "alSslStatsPostEncryptOctets"))
)
if mibBuilder.loadTexts:
    altigaSslStatsGroup.setStatus("current")
if mibBuilder.loadTexts:
    altigaSslStatsGroup.setDescription("The objects for SSL statistics.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

altigaSslStatsMibCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 3076, 1, 1, 31, 2, 1, 1, 1)
)
altigaSslStatsMibCompliance.setObjects(
    ("ALTIGA-SSL-STATS-MIB", "altigaSslStatsGroup")
)
if mibBuilder.loadTexts:
    altigaSslStatsMibCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    altigaSslStatsMibCompliance.setDescription("The compliance statement for agents which implement the Altiga SSL Statistics MIB.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "ALTIGA-SSL-STATS-MIB",
    **{"altigaSslStatsMibModule": altigaSslStatsMibModule,
       "altigaSslStatsMibConformance": altigaSslStatsMibConformance,
       "altigaSslStatsMibCompliances": altigaSslStatsMibCompliances,
       "altigaSslStatsMibCompliance": altigaSslStatsMibCompliance,
       "altigaSslStatsGroup": altigaSslStatsGroup,
       "alStatsSslGlobal": alStatsSslGlobal,
       "alSslStatsTotalSessions": alSslStatsTotalSessions,
       "alSslStatsActiveSessions": alSslStatsActiveSessions,
       "alSslStatsMaxSessions": alSslStatsMaxSessions,
       "alSslStatsPreDecryptOctets": alSslStatsPreDecryptOctets,
       "alSslStatsPostDecryptOctets": alSslStatsPostDecryptOctets,
       "alSslStatsPreEncryptOctets": alSslStatsPreEncryptOctets,
       "alSslStatsPostEncryptOctets": alSslStatsPostEncryptOctets}
)
