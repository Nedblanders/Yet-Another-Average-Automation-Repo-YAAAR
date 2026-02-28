# SNMP MIB module (ALTIGA-PPP-STATS-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\ALTIGA-PPP-STATS-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:03:59 2026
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

(alPppMibModule,) = mibBuilder.importSymbols(
    "ALTIGA-GLOBAL-REG",
    "alPppMibModule")

(alPppGroup,
 alStatsPpp) = mibBuilder.importSymbols(
    "ALTIGA-MIB",
    "alPppGroup",
    "alStatsPpp")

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
 TextualConvention,
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "RowStatus",
    "TextualConvention",
    "TruthValue")


# MODULE-IDENTITY

altigaPppStatsMibModule = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 3076, 1, 1, 11, 2)
)
if mibBuilder.loadTexts:
    altigaPppStatsMibModule.setRevisions(
        ("2002-09-05 13:00",
         "2002-07-10 00:00")
    )
if mibBuilder.loadTexts:
    altigaPppStatsMibModule.setLastUpdated("200209051300Z")
if mibBuilder.loadTexts:
    altigaPppStatsMibModule.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    altigaPppStatsMibModule.setContactInfo("Cisco Systems 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-cvpn3000@cisco.com")
if mibBuilder.loadTexts:
    altigaPppStatsMibModule.setDescription("The Altiga PPP Statistics MIB models counters and objects that are of management interest for PPP. Acronyms The following acronyms are used in this document: MIB: Management Information Base MPPC: Microsoft Point-to-Point Compression MPPE: Microsoft Point-to-Point Encryption PPP: Point-to-Point Protocol ")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_AltigaPppStatsMibConformance_ObjectIdentity = ObjectIdentity
altigaPppStatsMibConformance = _AltigaPppStatsMibConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 3076, 1, 1, 11, 2, 1)
)
_AltigaPppStatsMibCompliances_ObjectIdentity = ObjectIdentity
altigaPppStatsMibCompliances = _AltigaPppStatsMibCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 3076, 1, 1, 11, 2, 1, 1)
)
_AlStatsPppGlobal_ObjectIdentity = ObjectIdentity
alStatsPppGlobal = _AlStatsPppGlobal_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 2, 6, 1)
)
_AlPppStatsTable_Object = MibTable
alPppStatsTable = _AlPppStatsTable_Object(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 2, 6, 2)
)
if mibBuilder.loadTexts:
    alPppStatsTable.setStatus("current")
if mibBuilder.loadTexts:
    alPppStatsTable.setDescription("List of active PPP links.")
_AlPppStatsEntry_Object = MibTableRow
alPppStatsEntry = _AlPppStatsEntry_Object(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 2, 6, 2, 1)
)
alPppStatsEntry.setIndexNames(
    (0, "ALTIGA-PPP-STATS-MIB", "alPppStatsIfIndex"),
)
if mibBuilder.loadTexts:
    alPppStatsEntry.setStatus("current")
if mibBuilder.loadTexts:
    alPppStatsEntry.setDescription("An entry in the alPppStatsTable.")
_AlPppStatsRowStatus_Type = RowStatus
_AlPppStatsRowStatus_Object = MibTableColumn
alPppStatsRowStatus = _AlPppStatsRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 2, 6, 2, 1, 1),
    _AlPppStatsRowStatus_Type()
)
alPppStatsRowStatus.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    alPppStatsRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    alPppStatsRowStatus.setDescription("The status of this row. Used to terminate the session.")


class _AlPppStatsIfIndex_Type(Integer32):
    """Custom type alPppStatsIfIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_AlPppStatsIfIndex_Type.__name__ = "Integer32"
_AlPppStatsIfIndex_Object = MibTableColumn
alPppStatsIfIndex = _AlPppStatsIfIndex_Object(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 2, 6, 2, 1, 2),
    _AlPppStatsIfIndex_Type()
)
alPppStatsIfIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    alPppStatsIfIndex.setStatus("current")
if mibBuilder.loadTexts:
    alPppStatsIfIndex.setDescription("The index of this row.")
_AlPppStatsOctetsSent_Type = Counter32
_AlPppStatsOctetsSent_Object = MibTableColumn
alPppStatsOctetsSent = _AlPppStatsOctetsSent_Object(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 2, 6, 2, 1, 3),
    _AlPppStatsOctetsSent_Type()
)
alPppStatsOctetsSent.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    alPppStatsOctetsSent.setStatus("current")
if mibBuilder.loadTexts:
    alPppStatsOctetsSent.setDescription("The number of octets sent during this session.")
_AlPppStatsOctetsRcvd_Type = Counter32
_AlPppStatsOctetsRcvd_Object = MibTableColumn
alPppStatsOctetsRcvd = _AlPppStatsOctetsRcvd_Object(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 2, 6, 2, 1, 4),
    _AlPppStatsOctetsRcvd_Type()
)
alPppStatsOctetsRcvd.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    alPppStatsOctetsRcvd.setStatus("current")
if mibBuilder.loadTexts:
    alPppStatsOctetsRcvd.setDescription("The number of octets received during this session.")
_AlPppStatsPacketsSent_Type = Counter32
_AlPppStatsPacketsSent_Object = MibTableColumn
alPppStatsPacketsSent = _AlPppStatsPacketsSent_Object(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 2, 6, 2, 1, 5),
    _AlPppStatsPacketsSent_Type()
)
alPppStatsPacketsSent.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    alPppStatsPacketsSent.setStatus("current")
if mibBuilder.loadTexts:
    alPppStatsPacketsSent.setDescription("The number of packets sent during this session.")
_AlPppStatsPacketsRcvd_Type = Counter32
_AlPppStatsPacketsRcvd_Object = MibTableColumn
alPppStatsPacketsRcvd = _AlPppStatsPacketsRcvd_Object(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 2, 6, 2, 1, 6),
    _AlPppStatsPacketsRcvd_Type()
)
alPppStatsPacketsRcvd.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    alPppStatsPacketsRcvd.setStatus("current")
if mibBuilder.loadTexts:
    alPppStatsPacketsRcvd.setDescription("The number of packets received during this session.")
_AlPppStatsMppcStatus_Type = TruthValue
_AlPppStatsMppcStatus_Object = MibTableColumn
alPppStatsMppcStatus = _AlPppStatsMppcStatus_Object(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 2, 6, 2, 1, 7),
    _AlPppStatsMppcStatus_Type()
)
alPppStatsMppcStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    alPppStatsMppcStatus.setStatus("current")
if mibBuilder.loadTexts:
    alPppStatsMppcStatus.setDescription("The status of the MPPC setting during this session.")
_AlPppStatsMppeStatus_Type = TruthValue
_AlPppStatsMppeStatus_Object = MibTableColumn
alPppStatsMppeStatus = _AlPppStatsMppeStatus_Object(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 2, 6, 2, 1, 8),
    _AlPppStatsMppeStatus_Type()
)
alPppStatsMppeStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    alPppStatsMppeStatus.setStatus("current")
if mibBuilder.loadTexts:
    alPppStatsMppeStatus.setDescription("The status of the MPPE setting during this session.")
_AlPppStatsMppcMppeReset_Type = Counter32
_AlPppStatsMppcMppeReset_Object = MibTableColumn
alPppStatsMppcMppeReset = _AlPppStatsMppcMppeReset_Object(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 2, 6, 2, 1, 9),
    _AlPppStatsMppcMppeReset_Type()
)
alPppStatsMppcMppeReset.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    alPppStatsMppcMppeReset.setStatus("current")
if mibBuilder.loadTexts:
    alPppStatsMppcMppeReset.setDescription("The reset MPPC and MPPE counts for this session.")
_AlPppStatsMppcOctSentAfterComp_Type = Counter32
_AlPppStatsMppcOctSentAfterComp_Object = MibTableColumn
alPppStatsMppcOctSentAfterComp = _AlPppStatsMppcOctSentAfterComp_Object(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 2, 6, 2, 1, 10),
    _AlPppStatsMppcOctSentAfterComp_Type()
)
alPppStatsMppcOctSentAfterComp.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    alPppStatsMppcOctSentAfterComp.setStatus("current")
if mibBuilder.loadTexts:
    alPppStatsMppcOctSentAfterComp.setDescription("The number of octets sent after compression during this session.")
_AlPppStatsMppcOctSentBeforeComp_Type = Counter32
_AlPppStatsMppcOctSentBeforeComp_Object = MibTableColumn
alPppStatsMppcOctSentBeforeComp = _AlPppStatsMppcOctSentBeforeComp_Object(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 2, 6, 2, 1, 11),
    _AlPppStatsMppcOctSentBeforeComp_Type()
)
alPppStatsMppcOctSentBeforeComp.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    alPppStatsMppcOctSentBeforeComp.setStatus("current")
if mibBuilder.loadTexts:
    alPppStatsMppcOctSentBeforeComp.setDescription("The number of octets sent before compression during this session.")
_AlPppStatsMppcOctSentUnComp_Type = Counter32
_AlPppStatsMppcOctSentUnComp_Object = MibTableColumn
alPppStatsMppcOctSentUnComp = _AlPppStatsMppcOctSentUnComp_Object(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 2, 6, 2, 1, 12),
    _AlPppStatsMppcOctSentUnComp_Type()
)
alPppStatsMppcOctSentUnComp.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    alPppStatsMppcOctSentUnComp.setStatus("current")
if mibBuilder.loadTexts:
    alPppStatsMppcOctSentUnComp.setDescription("The number of octets sent uncompressed during this session.")
_AlPppStatsMppcOctRcvdBeforeDeComp_Type = Counter32
_AlPppStatsMppcOctRcvdBeforeDeComp_Object = MibTableColumn
alPppStatsMppcOctRcvdBeforeDeComp = _AlPppStatsMppcOctRcvdBeforeDeComp_Object(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 2, 6, 2, 1, 13),
    _AlPppStatsMppcOctRcvdBeforeDeComp_Type()
)
alPppStatsMppcOctRcvdBeforeDeComp.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    alPppStatsMppcOctRcvdBeforeDeComp.setStatus("current")
if mibBuilder.loadTexts:
    alPppStatsMppcOctRcvdBeforeDeComp.setDescription("The number of octets received before decompression during this session.")
_AlPppStatsMppcOctRcvdAfterDeComp_Type = Counter32
_AlPppStatsMppcOctRcvdAfterDeComp_Object = MibTableColumn
alPppStatsMppcOctRcvdAfterDeComp = _AlPppStatsMppcOctRcvdAfterDeComp_Object(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 2, 6, 2, 1, 14),
    _AlPppStatsMppcOctRcvdAfterDeComp_Type()
)
alPppStatsMppcOctRcvdAfterDeComp.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    alPppStatsMppcOctRcvdAfterDeComp.setStatus("current")
if mibBuilder.loadTexts:
    alPppStatsMppcOctRcvdAfterDeComp.setDescription("The number of octets received after decompression during this session.")
_AlPppStatsMppcOctRcvdUnComp_Type = Counter32
_AlPppStatsMppcOctRcvdUnComp_Object = MibTableColumn
alPppStatsMppcOctRcvdUnComp = _AlPppStatsMppcOctRcvdUnComp_Object(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 2, 6, 2, 1, 15),
    _AlPppStatsMppcOctRcvdUnComp_Type()
)
alPppStatsMppcOctRcvdUnComp.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    alPppStatsMppcOctRcvdUnComp.setStatus("current")
if mibBuilder.loadTexts:
    alPppStatsMppcOctRcvdUnComp.setDescription("The number of octets received uncompressed during this session.")
_AlStatsPppMppcGlobal_ObjectIdentity = ObjectIdentity
alStatsPppMppcGlobal = _AlStatsPppMppcGlobal_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 2, 6, 3)
)
_AlPppStatsGlobMppcMppeResetsRcvd_Type = Counter32
_AlPppStatsGlobMppcMppeResetsRcvd_Object = MibScalar
alPppStatsGlobMppcMppeResetsRcvd = _AlPppStatsGlobMppcMppeResetsRcvd_Object(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 2, 6, 3, 1),
    _AlPppStatsGlobMppcMppeResetsRcvd_Type()
)
alPppStatsGlobMppcMppeResetsRcvd.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    alPppStatsGlobMppcMppeResetsRcvd.setStatus("current")
if mibBuilder.loadTexts:
    alPppStatsGlobMppcMppeResetsRcvd.setDescription("Reset the number of octets received.")
_AlPppStatsGlobMppcMppeResetsSent_Type = Counter32
_AlPppStatsGlobMppcMppeResetsSent_Object = MibScalar
alPppStatsGlobMppcMppeResetsSent = _AlPppStatsGlobMppcMppeResetsSent_Object(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 2, 6, 3, 2),
    _AlPppStatsGlobMppcMppeResetsSent_Type()
)
alPppStatsGlobMppcMppeResetsSent.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    alPppStatsGlobMppcMppeResetsSent.setStatus("current")
if mibBuilder.loadTexts:
    alPppStatsGlobMppcMppeResetsSent.setDescription("Reset the number of octets sent.")
_AlPppStatsGlobMppcOctSentAfterComp_Type = Counter32
_AlPppStatsGlobMppcOctSentAfterComp_Object = MibScalar
alPppStatsGlobMppcOctSentAfterComp = _AlPppStatsGlobMppcOctSentAfterComp_Object(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 2, 6, 3, 3),
    _AlPppStatsGlobMppcOctSentAfterComp_Type()
)
alPppStatsGlobMppcOctSentAfterComp.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    alPppStatsGlobMppcOctSentAfterComp.setStatus("current")
if mibBuilder.loadTexts:
    alPppStatsGlobMppcOctSentAfterComp.setDescription("Total number of octets sent after compression.")
_AlPppStatsGlobMppcOctSentBeforeComp_Type = Counter32
_AlPppStatsGlobMppcOctSentBeforeComp_Object = MibScalar
alPppStatsGlobMppcOctSentBeforeComp = _AlPppStatsGlobMppcOctSentBeforeComp_Object(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 2, 6, 3, 4),
    _AlPppStatsGlobMppcOctSentBeforeComp_Type()
)
alPppStatsGlobMppcOctSentBeforeComp.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    alPppStatsGlobMppcOctSentBeforeComp.setStatus("current")
if mibBuilder.loadTexts:
    alPppStatsGlobMppcOctSentBeforeComp.setDescription("Total number of octets sent before compression.")
_AlPppStatsGlobMppcOctSentUnComp_Type = Counter32
_AlPppStatsGlobMppcOctSentUnComp_Object = MibScalar
alPppStatsGlobMppcOctSentUnComp = _AlPppStatsGlobMppcOctSentUnComp_Object(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 2, 6, 3, 5),
    _AlPppStatsGlobMppcOctSentUnComp_Type()
)
alPppStatsGlobMppcOctSentUnComp.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    alPppStatsGlobMppcOctSentUnComp.setStatus("current")
if mibBuilder.loadTexts:
    alPppStatsGlobMppcOctSentUnComp.setDescription("Total number of octets sent uncompressed.")
_AlPppStatsGlobMppcOctRcvdBeforeDeComp_Type = Counter32
_AlPppStatsGlobMppcOctRcvdBeforeDeComp_Object = MibScalar
alPppStatsGlobMppcOctRcvdBeforeDeComp = _AlPppStatsGlobMppcOctRcvdBeforeDeComp_Object(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 2, 6, 3, 6),
    _AlPppStatsGlobMppcOctRcvdBeforeDeComp_Type()
)
alPppStatsGlobMppcOctRcvdBeforeDeComp.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    alPppStatsGlobMppcOctRcvdBeforeDeComp.setStatus("current")
if mibBuilder.loadTexts:
    alPppStatsGlobMppcOctRcvdBeforeDeComp.setDescription("Total number of octets received before decompression.")
_AlPppStatsGlobMppcOctRcvdAfterDeComp_Type = Counter32
_AlPppStatsGlobMppcOctRcvdAfterDeComp_Object = MibScalar
alPppStatsGlobMppcOctRcvdAfterDeComp = _AlPppStatsGlobMppcOctRcvdAfterDeComp_Object(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 2, 6, 3, 7),
    _AlPppStatsGlobMppcOctRcvdAfterDeComp_Type()
)
alPppStatsGlobMppcOctRcvdAfterDeComp.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    alPppStatsGlobMppcOctRcvdAfterDeComp.setStatus("current")
if mibBuilder.loadTexts:
    alPppStatsGlobMppcOctRcvdAfterDeComp.setDescription("Total number of octets received after decompression.")
_AlPppStatsGlobMppcOctRcvdUnComp_Type = Counter32
_AlPppStatsGlobMppcOctRcvdUnComp_Object = MibScalar
alPppStatsGlobMppcOctRcvdUnComp = _AlPppStatsGlobMppcOctRcvdUnComp_Object(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 2, 6, 3, 8),
    _AlPppStatsGlobMppcOctRcvdUnComp_Type()
)
alPppStatsGlobMppcOctRcvdUnComp.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    alPppStatsGlobMppcOctRcvdUnComp.setStatus("current")
if mibBuilder.loadTexts:
    alPppStatsGlobMppcOctRcvdUnComp.setDescription("Total number of octets received uncompressed.")

# Managed Objects groups

altigaPppStatsGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 1, 1, 6, 2)
)
altigaPppStatsGroup.setObjects(
      *(("ALTIGA-PPP-STATS-MIB", "alPppStatsRowStatus"),
        ("ALTIGA-PPP-STATS-MIB", "alPppStatsIfIndex"),
        ("ALTIGA-PPP-STATS-MIB", "alPppStatsOctetsSent"),
        ("ALTIGA-PPP-STATS-MIB", "alPppStatsOctetsRcvd"),
        ("ALTIGA-PPP-STATS-MIB", "alPppStatsPacketsSent"),
        ("ALTIGA-PPP-STATS-MIB", "alPppStatsPacketsRcvd"),
        ("ALTIGA-PPP-STATS-MIB", "alPppStatsMppcStatus"),
        ("ALTIGA-PPP-STATS-MIB", "alPppStatsMppeStatus"),
        ("ALTIGA-PPP-STATS-MIB", "alPppStatsMppcMppeReset"),
        ("ALTIGA-PPP-STATS-MIB", "alPppStatsMppcOctSentAfterComp"),
        ("ALTIGA-PPP-STATS-MIB", "alPppStatsMppcOctSentBeforeComp"),
        ("ALTIGA-PPP-STATS-MIB", "alPppStatsMppcOctSentUnComp"),
        ("ALTIGA-PPP-STATS-MIB", "alPppStatsMppcOctRcvdBeforeDeComp"),
        ("ALTIGA-PPP-STATS-MIB", "alPppStatsMppcOctRcvdAfterDeComp"),
        ("ALTIGA-PPP-STATS-MIB", "alPppStatsMppcOctRcvdUnComp"),
        ("ALTIGA-PPP-STATS-MIB", "alPppStatsGlobMppcMppeResetsRcvd"),
        ("ALTIGA-PPP-STATS-MIB", "alPppStatsGlobMppcMppeResetsSent"),
        ("ALTIGA-PPP-STATS-MIB", "alPppStatsGlobMppcOctSentAfterComp"),
        ("ALTIGA-PPP-STATS-MIB", "alPppStatsGlobMppcOctSentBeforeComp"),
        ("ALTIGA-PPP-STATS-MIB", "alPppStatsGlobMppcOctSentUnComp"),
        ("ALTIGA-PPP-STATS-MIB", "alPppStatsGlobMppcOctRcvdBeforeDeComp"),
        ("ALTIGA-PPP-STATS-MIB", "alPppStatsGlobMppcOctRcvdAfterDeComp"),
        ("ALTIGA-PPP-STATS-MIB", "alPppStatsGlobMppcOctRcvdUnComp"))
)
if mibBuilder.loadTexts:
    altigaPppStatsGroup.setStatus("current")
if mibBuilder.loadTexts:
    altigaPppStatsGroup.setDescription("The objects for PPP statistics.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

altigaPppStatsMibCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 3076, 1, 1, 11, 2, 1, 1, 1)
)
altigaPppStatsMibCompliance.setObjects(
    ("ALTIGA-PPP-STATS-MIB", "altigaPppStatsGroup")
)
if mibBuilder.loadTexts:
    altigaPppStatsMibCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    altigaPppStatsMibCompliance.setDescription("The compliance statement for agents which implement the Altiga PPP Statistics MIB.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "ALTIGA-PPP-STATS-MIB",
    **{"altigaPppStatsMibModule": altigaPppStatsMibModule,
       "altigaPppStatsMibConformance": altigaPppStatsMibConformance,
       "altigaPppStatsMibCompliances": altigaPppStatsMibCompliances,
       "altigaPppStatsMibCompliance": altigaPppStatsMibCompliance,
       "altigaPppStatsGroup": altigaPppStatsGroup,
       "alStatsPppGlobal": alStatsPppGlobal,
       "alPppStatsTable": alPppStatsTable,
       "alPppStatsEntry": alPppStatsEntry,
       "alPppStatsRowStatus": alPppStatsRowStatus,
       "alPppStatsIfIndex": alPppStatsIfIndex,
       "alPppStatsOctetsSent": alPppStatsOctetsSent,
       "alPppStatsOctetsRcvd": alPppStatsOctetsRcvd,
       "alPppStatsPacketsSent": alPppStatsPacketsSent,
       "alPppStatsPacketsRcvd": alPppStatsPacketsRcvd,
       "alPppStatsMppcStatus": alPppStatsMppcStatus,
       "alPppStatsMppeStatus": alPppStatsMppeStatus,
       "alPppStatsMppcMppeReset": alPppStatsMppcMppeReset,
       "alPppStatsMppcOctSentAfterComp": alPppStatsMppcOctSentAfterComp,
       "alPppStatsMppcOctSentBeforeComp": alPppStatsMppcOctSentBeforeComp,
       "alPppStatsMppcOctSentUnComp": alPppStatsMppcOctSentUnComp,
       "alPppStatsMppcOctRcvdBeforeDeComp": alPppStatsMppcOctRcvdBeforeDeComp,
       "alPppStatsMppcOctRcvdAfterDeComp": alPppStatsMppcOctRcvdAfterDeComp,
       "alPppStatsMppcOctRcvdUnComp": alPppStatsMppcOctRcvdUnComp,
       "alStatsPppMppcGlobal": alStatsPppMppcGlobal,
       "alPppStatsGlobMppcMppeResetsRcvd": alPppStatsGlobMppcMppeResetsRcvd,
       "alPppStatsGlobMppcMppeResetsSent": alPppStatsGlobMppcMppeResetsSent,
       "alPppStatsGlobMppcOctSentAfterComp": alPppStatsGlobMppcOctSentAfterComp,
       "alPppStatsGlobMppcOctSentBeforeComp": alPppStatsGlobMppcOctSentBeforeComp,
       "alPppStatsGlobMppcOctSentUnComp": alPppStatsGlobMppcOctSentUnComp,
       "alPppStatsGlobMppcOctRcvdBeforeDeComp": alPppStatsGlobMppcOctRcvdBeforeDeComp,
       "alPppStatsGlobMppcOctRcvdAfterDeComp": alPppStatsGlobMppcOctRcvdAfterDeComp,
       "alPppStatsGlobMppcOctRcvdUnComp": alPppStatsGlobMppcOctRcvdUnComp}
)
