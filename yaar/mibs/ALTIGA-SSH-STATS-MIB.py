# SNMP MIB module (ALTIGA-SSH-STATS-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\ALTIGA-SSH-STATS-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:04:07 2026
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

(alSshMibModule,) = mibBuilder.importSymbols(
    "ALTIGA-GLOBAL-REG",
    "alSshMibModule")

(alSshGroup,
 alStatsSsh) = mibBuilder.importSymbols(
    "ALTIGA-MIB",
    "alSshGroup",
    "alStatsSsh")

(EncryptionAlgorithm,) = mibBuilder.importSymbols(
    "ALTIGA-SESSION-STATS-MIB",
    "EncryptionAlgorithm")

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

altigaSshStatsMibModule = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 3076, 1, 1, 40, 2)
)
if mibBuilder.loadTexts:
    altigaSshStatsMibModule.setRevisions(
        ("2002-09-05 13:00",
         "2002-07-10 00:00")
    )
if mibBuilder.loadTexts:
    altigaSshStatsMibModule.setLastUpdated("200209051300Z")
if mibBuilder.loadTexts:
    altigaSshStatsMibModule.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    altigaSshStatsMibModule.setContactInfo("Cisco Systems 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-cvpn3000@cisco.com")
if mibBuilder.loadTexts:
    altigaSshStatsMibModule.setDescription("The Altiga SSH Statistics MIB models counters and objects that are of management interest for SSH. Acronyms The following acronyms are used in this document: MIB: Management Information Base SSH: Secure Shell ")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_AltigaSshStatsMibConformance_ObjectIdentity = ObjectIdentity
altigaSshStatsMibConformance = _AltigaSshStatsMibConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 3076, 1, 1, 40, 2, 1)
)
_AltigaSshStatsMibCompliances_ObjectIdentity = ObjectIdentity
altigaSshStatsMibCompliances = _AltigaSshStatsMibCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 3076, 1, 1, 40, 2, 1, 1)
)
_AlStatsSshGlobal_ObjectIdentity = ObjectIdentity
alStatsSshGlobal = _AlStatsSshGlobal_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 2, 35, 1)
)
_AlSshStatsOctetsSent_Type = Counter32
_AlSshStatsOctetsSent_Object = MibScalar
alSshStatsOctetsSent = _AlSshStatsOctetsSent_Object(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 2, 35, 1, 1),
    _AlSshStatsOctetsSent_Type()
)
alSshStatsOctetsSent.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    alSshStatsOctetsSent.setStatus("current")
if mibBuilder.loadTexts:
    alSshStatsOctetsSent.setDescription("The number of octets sent.")
_AlSshStatsOctetsRcvd_Type = Counter32
_AlSshStatsOctetsRcvd_Object = MibScalar
alSshStatsOctetsRcvd = _AlSshStatsOctetsRcvd_Object(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 2, 35, 1, 2),
    _AlSshStatsOctetsRcvd_Type()
)
alSshStatsOctetsRcvd.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    alSshStatsOctetsRcvd.setStatus("current")
if mibBuilder.loadTexts:
    alSshStatsOctetsRcvd.setDescription("The number of octets received.")
_AlSshStatsPacketsSent_Type = Counter32
_AlSshStatsPacketsSent_Object = MibScalar
alSshStatsPacketsSent = _AlSshStatsPacketsSent_Object(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 2, 35, 1, 3),
    _AlSshStatsPacketsSent_Type()
)
alSshStatsPacketsSent.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    alSshStatsPacketsSent.setStatus("current")
if mibBuilder.loadTexts:
    alSshStatsPacketsSent.setDescription("The number of packets.")
_AlSshStatsPacketsRcvd_Type = Counter32
_AlSshStatsPacketsRcvd_Object = MibScalar
alSshStatsPacketsRcvd = _AlSshStatsPacketsRcvd_Object(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 2, 35, 1, 4),
    _AlSshStatsPacketsRcvd_Type()
)
alSshStatsPacketsRcvd.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    alSshStatsPacketsRcvd.setStatus("current")
if mibBuilder.loadTexts:
    alSshStatsPacketsRcvd.setDescription("The number of packets received.")
_AlSshStatsTotalSessions_Type = Counter32
_AlSshStatsTotalSessions_Object = MibScalar
alSshStatsTotalSessions = _AlSshStatsTotalSessions_Object(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 2, 35, 1, 5),
    _AlSshStatsTotalSessions_Type()
)
alSshStatsTotalSessions.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    alSshStatsTotalSessions.setStatus("current")
if mibBuilder.loadTexts:
    alSshStatsTotalSessions.setDescription("The total number of SSH sessions established.")
_AlSshStatsActiveSessions_Type = Gauge32
_AlSshStatsActiveSessions_Object = MibScalar
alSshStatsActiveSessions = _AlSshStatsActiveSessions_Object(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 2, 35, 1, 6),
    _AlSshStatsActiveSessions_Type()
)
alSshStatsActiveSessions.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    alSshStatsActiveSessions.setStatus("current")
if mibBuilder.loadTexts:
    alSshStatsActiveSessions.setDescription("The number of active sessions.")
_AlSshStatsMaxSessions_Type = Counter32
_AlSshStatsMaxSessions_Object = MibScalar
alSshStatsMaxSessions = _AlSshStatsMaxSessions_Object(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 2, 35, 1, 7),
    _AlSshStatsMaxSessions_Type()
)
alSshStatsMaxSessions.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    alSshStatsMaxSessions.setStatus("current")
if mibBuilder.loadTexts:
    alSshStatsMaxSessions.setDescription("The maximum number of active sessions that existed at one any time.")
_AlSshStatsSessionTable_Object = MibTable
alSshStatsSessionTable = _AlSshStatsSessionTable_Object(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 2, 35, 2)
)
if mibBuilder.loadTexts:
    alSshStatsSessionTable.setStatus("current")
if mibBuilder.loadTexts:
    alSshStatsSessionTable.setDescription("List of active HTTP sessions.")
_AlSshStatsSessionEntry_Object = MibTableRow
alSshStatsSessionEntry = _AlSshStatsSessionEntry_Object(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 2, 35, 2, 1)
)
alSshStatsSessionEntry.setIndexNames(
    (0, "ALTIGA-SSH-STATS-MIB", "alSshStatsSessionIndex"),
)
if mibBuilder.loadTexts:
    alSshStatsSessionEntry.setStatus("current")
if mibBuilder.loadTexts:
    alSshStatsSessionEntry.setDescription("An entry in the alSshStatsSessionTable.")
_AlSshStatsSessionIndex_Type = Integer32
_AlSshStatsSessionIndex_Object = MibTableColumn
alSshStatsSessionIndex = _AlSshStatsSessionIndex_Object(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 2, 35, 2, 1, 1),
    _AlSshStatsSessionIndex_Type()
)
alSshStatsSessionIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    alSshStatsSessionIndex.setStatus("current")
if mibBuilder.loadTexts:
    alSshStatsSessionIndex.setDescription("Index of this session.")
_AlSshStatsSessionName_Type = DisplayString
_AlSshStatsSessionName_Object = MibTableColumn
alSshStatsSessionName = _AlSshStatsSessionName_Object(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 2, 35, 2, 1, 2),
    _AlSshStatsSessionName_Type()
)
alSshStatsSessionName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    alSshStatsSessionName.setStatus("current")
if mibBuilder.loadTexts:
    alSshStatsSessionName.setDescription("Name of the administrator using this session.")
_AlSshStatsSessionIpAddr_Type = IpAddress
_AlSshStatsSessionIpAddr_Object = MibTableColumn
alSshStatsSessionIpAddr = _AlSshStatsSessionIpAddr_Object(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 2, 35, 2, 1, 3),
    _AlSshStatsSessionIpAddr_Type()
)
alSshStatsSessionIpAddr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    alSshStatsSessionIpAddr.setStatus("current")
if mibBuilder.loadTexts:
    alSshStatsSessionIpAddr.setDescription("Remote IP address of this session..")
_AlSshStatsSessionPort_Type = Unsigned32
_AlSshStatsSessionPort_Object = MibTableColumn
alSshStatsSessionPort = _AlSshStatsSessionPort_Object(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 2, 35, 2, 1, 4),
    _AlSshStatsSessionPort_Type()
)
alSshStatsSessionPort.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    alSshStatsSessionPort.setStatus("current")
if mibBuilder.loadTexts:
    alSshStatsSessionPort.setDescription("Remote IP port address of this session..")
_AlSshStatsSessionStartTime_Type = TimeTicks
_AlSshStatsSessionStartTime_Object = MibTableColumn
alSshStatsSessionStartTime = _AlSshStatsSessionStartTime_Object(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 2, 35, 2, 1, 5),
    _AlSshStatsSessionStartTime_Type()
)
alSshStatsSessionStartTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    alSshStatsSessionStartTime.setStatus("current")
if mibBuilder.loadTexts:
    alSshStatsSessionStartTime.setDescription("Login time of this session.")
_AlSshStatsSessionLoginTime_Type = Unsigned32
_AlSshStatsSessionLoginTime_Object = MibTableColumn
alSshStatsSessionLoginTime = _AlSshStatsSessionLoginTime_Object(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 2, 35, 2, 1, 6),
    _AlSshStatsSessionLoginTime_Type()
)
alSshStatsSessionLoginTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    alSshStatsSessionLoginTime.setStatus("current")
if mibBuilder.loadTexts:
    alSshStatsSessionLoginTime.setDescription("time_t value of the concentrator at the start of this session.")
_AlSshStatsSessionEncr_Type = EncryptionAlgorithm
_AlSshStatsSessionEncr_Object = MibTableColumn
alSshStatsSessionEncr = _AlSshStatsSessionEncr_Object(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 2, 35, 2, 1, 7),
    _AlSshStatsSessionEncr_Type()
)
alSshStatsSessionEncr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    alSshStatsSessionEncr.setStatus("current")
if mibBuilder.loadTexts:
    alSshStatsSessionEncr.setDescription("The type of encryption algorithm used for this session.")
_AlSshStatsSessionOctetsSent_Type = Counter32
_AlSshStatsSessionOctetsSent_Object = MibTableColumn
alSshStatsSessionOctetsSent = _AlSshStatsSessionOctetsSent_Object(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 2, 35, 2, 1, 8),
    _AlSshStatsSessionOctetsSent_Type()
)
alSshStatsSessionOctetsSent.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    alSshStatsSessionOctetsSent.setStatus("current")
if mibBuilder.loadTexts:
    alSshStatsSessionOctetsSent.setDescription("Number of octets sent during this session.")
_AlSshStatsSessionOctetsRcvd_Type = Counter32
_AlSshStatsSessionOctetsRcvd_Object = MibTableColumn
alSshStatsSessionOctetsRcvd = _AlSshStatsSessionOctetsRcvd_Object(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 2, 35, 2, 1, 9),
    _AlSshStatsSessionOctetsRcvd_Type()
)
alSshStatsSessionOctetsRcvd.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    alSshStatsSessionOctetsRcvd.setStatus("current")
if mibBuilder.loadTexts:
    alSshStatsSessionOctetsRcvd.setDescription("Number of octets received during this session.")
_AlSshStatsSessionPacketsSent_Type = Counter32
_AlSshStatsSessionPacketsSent_Object = MibTableColumn
alSshStatsSessionPacketsSent = _AlSshStatsSessionPacketsSent_Object(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 2, 35, 2, 1, 10),
    _AlSshStatsSessionPacketsSent_Type()
)
alSshStatsSessionPacketsSent.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    alSshStatsSessionPacketsSent.setStatus("current")
if mibBuilder.loadTexts:
    alSshStatsSessionPacketsSent.setDescription("Number of packets sent during this session.")
_AlSshStatsSessionPacketsRcvd_Type = Counter32
_AlSshStatsSessionPacketsRcvd_Object = MibTableColumn
alSshStatsSessionPacketsRcvd = _AlSshStatsSessionPacketsRcvd_Object(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 2, 35, 2, 1, 11),
    _AlSshStatsSessionPacketsRcvd_Type()
)
alSshStatsSessionPacketsRcvd.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    alSshStatsSessionPacketsRcvd.setStatus("current")
if mibBuilder.loadTexts:
    alSshStatsSessionPacketsRcvd.setDescription("Number of packets received during this session.")

# Managed Objects groups

altigaSshStatsGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 1, 1, 35, 2)
)
altigaSshStatsGroup.setObjects(
      *(("ALTIGA-SSH-STATS-MIB", "alSshStatsOctetsSent"),
        ("ALTIGA-SSH-STATS-MIB", "alSshStatsOctetsRcvd"),
        ("ALTIGA-SSH-STATS-MIB", "alSshStatsPacketsSent"),
        ("ALTIGA-SSH-STATS-MIB", "alSshStatsPacketsRcvd"),
        ("ALTIGA-SSH-STATS-MIB", "alSshStatsTotalSessions"),
        ("ALTIGA-SSH-STATS-MIB", "alSshStatsActiveSessions"),
        ("ALTIGA-SSH-STATS-MIB", "alSshStatsMaxSessions"),
        ("ALTIGA-SSH-STATS-MIB", "alSshStatsSessionIndex"),
        ("ALTIGA-SSH-STATS-MIB", "alSshStatsSessionName"),
        ("ALTIGA-SSH-STATS-MIB", "alSshStatsSessionIpAddr"),
        ("ALTIGA-SSH-STATS-MIB", "alSshStatsSessionPort"),
        ("ALTIGA-SSH-STATS-MIB", "alSshStatsSessionStartTime"),
        ("ALTIGA-SSH-STATS-MIB", "alSshStatsSessionLoginTime"),
        ("ALTIGA-SSH-STATS-MIB", "alSshStatsSessionEncr"),
        ("ALTIGA-SSH-STATS-MIB", "alSshStatsSessionOctetsSent"),
        ("ALTIGA-SSH-STATS-MIB", "alSshStatsSessionOctetsRcvd"),
        ("ALTIGA-SSH-STATS-MIB", "alSshStatsSessionPacketsSent"),
        ("ALTIGA-SSH-STATS-MIB", "alSshStatsSessionPacketsRcvd"))
)
if mibBuilder.loadTexts:
    altigaSshStatsGroup.setStatus("current")
if mibBuilder.loadTexts:
    altigaSshStatsGroup.setDescription("The objects for SSH statistics.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

altigaSshStatsMibCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 3076, 1, 1, 40, 2, 1, 1, 1)
)
altigaSshStatsMibCompliance.setObjects(
    ("ALTIGA-SSH-STATS-MIB", "altigaSshStatsGroup")
)
if mibBuilder.loadTexts:
    altigaSshStatsMibCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    altigaSshStatsMibCompliance.setDescription("The compliance statement for agents which implement the Altiga SSH Statistics MIB.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "ALTIGA-SSH-STATS-MIB",
    **{"altigaSshStatsMibModule": altigaSshStatsMibModule,
       "altigaSshStatsMibConformance": altigaSshStatsMibConformance,
       "altigaSshStatsMibCompliances": altigaSshStatsMibCompliances,
       "altigaSshStatsMibCompliance": altigaSshStatsMibCompliance,
       "altigaSshStatsGroup": altigaSshStatsGroup,
       "alStatsSshGlobal": alStatsSshGlobal,
       "alSshStatsOctetsSent": alSshStatsOctetsSent,
       "alSshStatsOctetsRcvd": alSshStatsOctetsRcvd,
       "alSshStatsPacketsSent": alSshStatsPacketsSent,
       "alSshStatsPacketsRcvd": alSshStatsPacketsRcvd,
       "alSshStatsTotalSessions": alSshStatsTotalSessions,
       "alSshStatsActiveSessions": alSshStatsActiveSessions,
       "alSshStatsMaxSessions": alSshStatsMaxSessions,
       "alSshStatsSessionTable": alSshStatsSessionTable,
       "alSshStatsSessionEntry": alSshStatsSessionEntry,
       "alSshStatsSessionIndex": alSshStatsSessionIndex,
       "alSshStatsSessionName": alSshStatsSessionName,
       "alSshStatsSessionIpAddr": alSshStatsSessionIpAddr,
       "alSshStatsSessionPort": alSshStatsSessionPort,
       "alSshStatsSessionStartTime": alSshStatsSessionStartTime,
       "alSshStatsSessionLoginTime": alSshStatsSessionLoginTime,
       "alSshStatsSessionEncr": alSshStatsSessionEncr,
       "alSshStatsSessionOctetsSent": alSshStatsSessionOctetsSent,
       "alSshStatsSessionOctetsRcvd": alSshStatsSessionOctetsRcvd,
       "alSshStatsSessionPacketsSent": alSshStatsSessionPacketsSent,
       "alSshStatsSessionPacketsRcvd": alSshStatsSessionPacketsRcvd}
)
