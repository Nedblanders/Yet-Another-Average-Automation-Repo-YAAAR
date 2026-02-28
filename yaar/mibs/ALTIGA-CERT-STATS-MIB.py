# SNMP MIB module (ALTIGA-CERT-STATS-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\ALTIGA-CERT-STATS-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:03:36 2026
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

(alCertMibModule,) = mibBuilder.importSymbols(
    "ALTIGA-GLOBAL-REG",
    "alCertMibModule")

(alCertGroup,
 alStatsCert) = mibBuilder.importSymbols(
    "ALTIGA-MIB",
    "alCertGroup",
    "alStatsCert")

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

altigaCertStatsMibModule = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 3076, 1, 1, 32, 2)
)
if mibBuilder.loadTexts:
    altigaCertStatsMibModule.setRevisions(
        ("2002-09-05 13:00",
         "2002-07-10 00:00")
    )
if mibBuilder.loadTexts:
    altigaCertStatsMibModule.setLastUpdated("200209051300Z")
if mibBuilder.loadTexts:
    altigaCertStatsMibModule.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    altigaCertStatsMibModule.setContactInfo("Cisco Systems 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-cvpn3000@cisco.com")
if mibBuilder.loadTexts:
    altigaCertStatsMibModule.setDescription("The Altiga Digital Certificates Statistics MIB models counters and objects that are of management interest for digital certificates. Acronyms The following acronyms are used in this document: CA: Certificate Authority CRL: Certificate Revocation List IP: Internet Protocol MIB: Management Information Base ")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_AltigaCertStatsMibConformance_ObjectIdentity = ObjectIdentity
altigaCertStatsMibConformance = _AltigaCertStatsMibConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 3076, 1, 1, 32, 2, 1)
)
_AltigaCertStatsMibCompliances_ObjectIdentity = ObjectIdentity
altigaCertStatsMibCompliances = _AltigaCertStatsMibCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 3076, 1, 1, 32, 2, 1, 1)
)
_AlStatsCertGlobal_ObjectIdentity = ObjectIdentity
alStatsCertGlobal = _AlStatsCertGlobal_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 2, 27, 1)
)
_AlCertStatsServerTable_Object = MibTable
alCertStatsServerTable = _AlCertStatsServerTable_Object(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 2, 27, 2)
)
if mibBuilder.loadTexts:
    alCertStatsServerTable.setStatus("current")
if mibBuilder.loadTexts:
    alCertStatsServerTable.setDescription("List table listing the CA servers.")
_AlCertStatsServerEntry_Object = MibTableRow
alCertStatsServerEntry = _AlCertStatsServerEntry_Object(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 2, 27, 2, 1)
)
alCertStatsServerEntry.setIndexNames(
    (0, "ALTIGA-CERT-STATS-MIB", "alCertStatsServerIndex"),
)
if mibBuilder.loadTexts:
    alCertStatsServerEntry.setStatus("current")
if mibBuilder.loadTexts:
    alCertStatsServerEntry.setDescription("An entry representing a CA server.")
_AlCertStatsServerIndex_Type = Integer32
_AlCertStatsServerIndex_Object = MibTableColumn
alCertStatsServerIndex = _AlCertStatsServerIndex_Object(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 2, 27, 2, 1, 1),
    _AlCertStatsServerIndex_Type()
)
alCertStatsServerIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    alCertStatsServerIndex.setStatus("current")
if mibBuilder.loadTexts:
    alCertStatsServerIndex.setDescription("Index of this CA.")
_AlCertStatsServerAddress_Type = IpAddress
_AlCertStatsServerAddress_Object = MibTableColumn
alCertStatsServerAddress = _AlCertStatsServerAddress_Object(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 2, 27, 2, 1, 2),
    _AlCertStatsServerAddress_Type()
)
alCertStatsServerAddress.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    alCertStatsServerAddress.setStatus("current")
if mibBuilder.loadTexts:
    alCertStatsServerAddress.setDescription("The IP address of this CA.")
_AlCertStatsServerPortNumber_Type = Integer32
_AlCertStatsServerPortNumber_Object = MibTableColumn
alCertStatsServerPortNumber = _AlCertStatsServerPortNumber_Object(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 2, 27, 2, 1, 3),
    _AlCertStatsServerPortNumber_Type()
)
alCertStatsServerPortNumber.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    alCertStatsServerPortNumber.setStatus("current")
if mibBuilder.loadTexts:
    alCertStatsServerPortNumber.setDescription("The port number of this CA.")
_AlCertStatsServerCertRequests_Type = Counter32
_AlCertStatsServerCertRequests_Object = MibTableColumn
alCertStatsServerCertRequests = _AlCertStatsServerCertRequests_Object(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 2, 27, 2, 1, 4),
    _AlCertStatsServerCertRequests_Type()
)
alCertStatsServerCertRequests.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    alCertStatsServerCertRequests.setStatus("current")
if mibBuilder.loadTexts:
    alCertStatsServerCertRequests.setDescription("The total number of certificate request packets sent to this CA since client start-up. This does not include retransmissions.")
_AlCertStatsServerCertRetransmissions_Type = Counter32
_AlCertStatsServerCertRetransmissions_Object = MibTableColumn
alCertStatsServerCertRetransmissions = _AlCertStatsServerCertRetransmissions_Object(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 2, 27, 2, 1, 5),
    _AlCertStatsServerCertRetransmissions_Type()
)
alCertStatsServerCertRetransmissions.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    alCertStatsServerCertRetransmissions.setStatus("current")
if mibBuilder.loadTexts:
    alCertStatsServerCertRetransmissions.setDescription("The total number of certificate request packets retransmitted to this CA since client start-up.")
_AlCertStatsServerCertRcvd_Type = Counter32
_AlCertStatsServerCertRcvd_Object = MibTableColumn
alCertStatsServerCertRcvd = _AlCertStatsServerCertRcvd_Object(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 2, 27, 2, 1, 6),
    _AlCertStatsServerCertRcvd_Type()
)
alCertStatsServerCertRcvd.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    alCertStatsServerCertRcvd.setStatus("current")
if mibBuilder.loadTexts:
    alCertStatsServerCertRcvd.setDescription("The total number of certificates received from this server since client start-up.")
_AlCertStatsServerCertPendingRequests_Type = Gauge32
_AlCertStatsServerCertPendingRequests_Object = MibTableColumn
alCertStatsServerCertPendingRequests = _AlCertStatsServerCertPendingRequests_Object(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 2, 27, 2, 1, 7),
    _AlCertStatsServerCertPendingRequests_Type()
)
alCertStatsServerCertPendingRequests.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    alCertStatsServerCertPendingRequests.setStatus("current")
if mibBuilder.loadTexts:
    alCertStatsServerCertPendingRequests.setDescription("The total number of certificate request packets destined for this server that have not yet timed out or received a response. This variable is incremented when certificate request is sent and decremented due to receipt of a certificate, a timeout or retransmission.")
_AlCertStatsServerCertTimeouts_Type = Counter32
_AlCertStatsServerCertTimeouts_Object = MibTableColumn
alCertStatsServerCertTimeouts = _AlCertStatsServerCertTimeouts_Object(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 2, 27, 2, 1, 8),
    _AlCertStatsServerCertTimeouts_Type()
)
alCertStatsServerCertTimeouts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    alCertStatsServerCertTimeouts.setStatus("current")
if mibBuilder.loadTexts:
    alCertStatsServerCertTimeouts.setDescription("The total number of certificate timeouts to this server since client startup.")
_AlCertStatsServerCRLRequests_Type = Counter32
_AlCertStatsServerCRLRequests_Object = MibTableColumn
alCertStatsServerCRLRequests = _AlCertStatsServerCRLRequests_Object(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 2, 27, 2, 1, 9),
    _AlCertStatsServerCRLRequests_Type()
)
alCertStatsServerCRLRequests.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    alCertStatsServerCRLRequests.setStatus("current")
if mibBuilder.loadTexts:
    alCertStatsServerCRLRequests.setDescription("The total number of CRL request packets sent to this CA since client start-up. This does not include retransmissions.")
_AlCertStatsServerCRLRetransmissions_Type = Counter32
_AlCertStatsServerCRLRetransmissions_Object = MibTableColumn
alCertStatsServerCRLRetransmissions = _AlCertStatsServerCRLRetransmissions_Object(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 2, 27, 2, 1, 10),
    _AlCertStatsServerCRLRetransmissions_Type()
)
alCertStatsServerCRLRetransmissions.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    alCertStatsServerCRLRetransmissions.setStatus("current")
if mibBuilder.loadTexts:
    alCertStatsServerCRLRetransmissions.setDescription("The total number of CRL request packets retransmitted to this CA since client start-up.")
_AlCertStatsServerCRLRcvd_Type = Counter32
_AlCertStatsServerCRLRcvd_Object = MibTableColumn
alCertStatsServerCRLRcvd = _AlCertStatsServerCRLRcvd_Object(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 2, 27, 2, 1, 11),
    _AlCertStatsServerCRLRcvd_Type()
)
alCertStatsServerCRLRcvd.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    alCertStatsServerCRLRcvd.setStatus("current")
if mibBuilder.loadTexts:
    alCertStatsServerCRLRcvd.setDescription("The total number of CRL received from this server since client start-up.")
_AlCertStatsServerCRLPendingRequests_Type = Gauge32
_AlCertStatsServerCRLPendingRequests_Object = MibTableColumn
alCertStatsServerCRLPendingRequests = _AlCertStatsServerCRLPendingRequests_Object(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 2, 27, 2, 1, 12),
    _AlCertStatsServerCRLPendingRequests_Type()
)
alCertStatsServerCRLPendingRequests.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    alCertStatsServerCRLPendingRequests.setStatus("current")
if mibBuilder.loadTexts:
    alCertStatsServerCRLPendingRequests.setDescription("The total number of CRL request packets destined for this server that have not yet timed out or received a response. This variable is incremented when certificate request is sent and decremented due to receipt of a certificate, a timeout or retransmission.")
_AlCertStatsServerCRLTimeouts_Type = Counter32
_AlCertStatsServerCRLTimeouts_Object = MibTableColumn
alCertStatsServerCRLTimeouts = _AlCertStatsServerCRLTimeouts_Object(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 2, 27, 2, 1, 13),
    _AlCertStatsServerCRLTimeouts_Type()
)
alCertStatsServerCRLTimeouts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    alCertStatsServerCRLTimeouts.setStatus("current")
if mibBuilder.loadTexts:
    alCertStatsServerCRLTimeouts.setDescription("The total number of CRL timeouts to this server since client startup.")

# Managed Objects groups

altigaCertStatsGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 1, 1, 27, 2)
)
altigaCertStatsGroup.setObjects(
      *(("ALTIGA-CERT-STATS-MIB", "alCertStatsServerIndex"),
        ("ALTIGA-CERT-STATS-MIB", "alCertStatsServerAddress"),
        ("ALTIGA-CERT-STATS-MIB", "alCertStatsServerPortNumber"),
        ("ALTIGA-CERT-STATS-MIB", "alCertStatsServerCertRequests"),
        ("ALTIGA-CERT-STATS-MIB", "alCertStatsServerCertRetransmissions"),
        ("ALTIGA-CERT-STATS-MIB", "alCertStatsServerCertRcvd"),
        ("ALTIGA-CERT-STATS-MIB", "alCertStatsServerCertPendingRequests"),
        ("ALTIGA-CERT-STATS-MIB", "alCertStatsServerCertTimeouts"),
        ("ALTIGA-CERT-STATS-MIB", "alCertStatsServerCRLRequests"),
        ("ALTIGA-CERT-STATS-MIB", "alCertStatsServerCRLRetransmissions"),
        ("ALTIGA-CERT-STATS-MIB", "alCertStatsServerCRLRcvd"),
        ("ALTIGA-CERT-STATS-MIB", "alCertStatsServerCRLPendingRequests"),
        ("ALTIGA-CERT-STATS-MIB", "alCertStatsServerCRLTimeouts"))
)
if mibBuilder.loadTexts:
    altigaCertStatsGroup.setStatus("current")
if mibBuilder.loadTexts:
    altigaCertStatsGroup.setDescription("The objects for Cert statistics.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

altigaCertStatsMibCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 3076, 1, 1, 32, 2, 1, 1, 1)
)
altigaCertStatsMibCompliance.setObjects(
    ("ALTIGA-CERT-STATS-MIB", "altigaCertStatsGroup")
)
if mibBuilder.loadTexts:
    altigaCertStatsMibCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    altigaCertStatsMibCompliance.setDescription("The compliance statement for agents which implement the Altiga Digital Certificates Statistics MIB.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "ALTIGA-CERT-STATS-MIB",
    **{"altigaCertStatsMibModule": altigaCertStatsMibModule,
       "altigaCertStatsMibConformance": altigaCertStatsMibConformance,
       "altigaCertStatsMibCompliances": altigaCertStatsMibCompliances,
       "altigaCertStatsMibCompliance": altigaCertStatsMibCompliance,
       "altigaCertStatsGroup": altigaCertStatsGroup,
       "alStatsCertGlobal": alStatsCertGlobal,
       "alCertStatsServerTable": alCertStatsServerTable,
       "alCertStatsServerEntry": alCertStatsServerEntry,
       "alCertStatsServerIndex": alCertStatsServerIndex,
       "alCertStatsServerAddress": alCertStatsServerAddress,
       "alCertStatsServerPortNumber": alCertStatsServerPortNumber,
       "alCertStatsServerCertRequests": alCertStatsServerCertRequests,
       "alCertStatsServerCertRetransmissions": alCertStatsServerCertRetransmissions,
       "alCertStatsServerCertRcvd": alCertStatsServerCertRcvd,
       "alCertStatsServerCertPendingRequests": alCertStatsServerCertPendingRequests,
       "alCertStatsServerCertTimeouts": alCertStatsServerCertTimeouts,
       "alCertStatsServerCRLRequests": alCertStatsServerCRLRequests,
       "alCertStatsServerCRLRetransmissions": alCertStatsServerCRLRetransmissions,
       "alCertStatsServerCRLRcvd": alCertStatsServerCRLRcvd,
       "alCertStatsServerCRLPendingRequests": alCertStatsServerCRLPendingRequests,
       "alCertStatsServerCRLTimeouts": alCertStatsServerCRLTimeouts}
)
