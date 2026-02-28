# SNMP MIB module (ALTIGA-FTP-STATS-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\ALTIGA-FTP-STATS-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:03:44 2026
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

(alFtpMibModule,) = mibBuilder.importSymbols(
    "ALTIGA-GLOBAL-REG",
    "alFtpMibModule")

(alFtpGroup,
 alStatsFtp) = mibBuilder.importSymbols(
    "ALTIGA-MIB",
    "alFtpGroup",
    "alStatsFtp")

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

altigaFtpStatsMibModule = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 3076, 1, 1, 17, 2)
)
if mibBuilder.loadTexts:
    altigaFtpStatsMibModule.setRevisions(
        ("2002-09-05 13:00",
         "2002-07-10 00:00")
    )
if mibBuilder.loadTexts:
    altigaFtpStatsMibModule.setLastUpdated("200209051300Z")
if mibBuilder.loadTexts:
    altigaFtpStatsMibModule.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    altigaFtpStatsMibModule.setContactInfo("Cisco Systems 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-cvpn3000@cisco.com")
if mibBuilder.loadTexts:
    altigaFtpStatsMibModule.setDescription("The Altiga FTP Statistics MIB models counters and objects that are of management interest for FTP. Acronyms The following acronyms are used in this document: FTP: File Transfer Protocol MIB: Management Information Base ")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_AltigaFtpStatsMibConformance_ObjectIdentity = ObjectIdentity
altigaFtpStatsMibConformance = _AltigaFtpStatsMibConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 3076, 1, 1, 17, 2, 1)
)
_AltigaFtpStatsMibCompliances_ObjectIdentity = ObjectIdentity
altigaFtpStatsMibCompliances = _AltigaFtpStatsMibCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 3076, 1, 1, 17, 2, 1, 1)
)
_AlStatsFtpServerGlobal_ObjectIdentity = ObjectIdentity
alStatsFtpServerGlobal = _AlStatsFtpServerGlobal_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 2, 12, 1)
)
_AlStatsFtpClientGlobal_ObjectIdentity = ObjectIdentity
alStatsFtpClientGlobal = _AlStatsFtpClientGlobal_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 2, 12, 2)
)
_AlFtpClientStatsMaxSess_Type = Gauge32
_AlFtpClientStatsMaxSess_Object = MibScalar
alFtpClientStatsMaxSess = _AlFtpClientStatsMaxSess_Object(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 2, 12, 2, 1),
    _AlFtpClientStatsMaxSess_Type()
)
alFtpClientStatsMaxSess.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    alFtpClientStatsMaxSess.setStatus("current")
if mibBuilder.loadTexts:
    alFtpClientStatsMaxSess.setDescription("The current maximum number of FTP client sessions.")
_AlFtpClientStatsTotalSess_Type = Counter32
_AlFtpClientStatsTotalSess_Object = MibScalar
alFtpClientStatsTotalSess = _AlFtpClientStatsTotalSess_Object(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 2, 12, 2, 2),
    _AlFtpClientStatsTotalSess_Type()
)
alFtpClientStatsTotalSess.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    alFtpClientStatsTotalSess.setStatus("current")
if mibBuilder.loadTexts:
    alFtpClientStatsTotalSess.setDescription("The total number of FTP client sessions since boot.")
_AlFtpClientStatsGoodConns_Type = Counter32
_AlFtpClientStatsGoodConns_Object = MibScalar
alFtpClientStatsGoodConns = _AlFtpClientStatsGoodConns_Object(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 2, 12, 2, 3),
    _AlFtpClientStatsGoodConns_Type()
)
alFtpClientStatsGoodConns.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    alFtpClientStatsGoodConns.setStatus("current")
if mibBuilder.loadTexts:
    alFtpClientStatsGoodConns.setDescription("The total number of successful FTP client connections since boot.")
_AlFtpClientStatsBadConns_Type = Counter32
_AlFtpClientStatsBadConns_Object = MibScalar
alFtpClientStatsBadConns = _AlFtpClientStatsBadConns_Object(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 2, 12, 2, 4),
    _AlFtpClientStatsBadConns_Type()
)
alFtpClientStatsBadConns.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    alFtpClientStatsBadConns.setStatus("current")
if mibBuilder.loadTexts:
    alFtpClientStatsBadConns.setDescription("The total number of unsuccessful FTP client connections since boot.")
_AlFtpClientStatsGoodDataConns_Type = Counter32
_AlFtpClientStatsGoodDataConns_Object = MibScalar
alFtpClientStatsGoodDataConns = _AlFtpClientStatsGoodDataConns_Object(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 2, 12, 2, 5),
    _AlFtpClientStatsGoodDataConns_Type()
)
alFtpClientStatsGoodDataConns.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    alFtpClientStatsGoodDataConns.setStatus("current")
if mibBuilder.loadTexts:
    alFtpClientStatsGoodDataConns.setDescription("The total number of successful FTP client data-socket connections since boot.")
_AlFtpClientStatsBadDataConns_Type = Counter32
_AlFtpClientStatsBadDataConns_Object = MibScalar
alFtpClientStatsBadDataConns = _AlFtpClientStatsBadDataConns_Object(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 2, 12, 2, 6),
    _AlFtpClientStatsBadDataConns_Type()
)
alFtpClientStatsBadDataConns.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    alFtpClientStatsBadDataConns.setStatus("current")
if mibBuilder.loadTexts:
    alFtpClientStatsBadDataConns.setDescription("The total number of unsuccessful FTP client data-socket connections since boot.")
_AlFtpClientStatsGoodFileXfers_Type = Counter32
_AlFtpClientStatsGoodFileXfers_Object = MibScalar
alFtpClientStatsGoodFileXfers = _AlFtpClientStatsGoodFileXfers_Object(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 2, 12, 2, 7),
    _AlFtpClientStatsGoodFileXfers_Type()
)
alFtpClientStatsGoodFileXfers.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    alFtpClientStatsGoodFileXfers.setStatus("current")
if mibBuilder.loadTexts:
    alFtpClientStatsGoodFileXfers.setDescription("The number of successful FTP client file transfers since boot.")
_AlFtpClientStatsBadFileXfers_Type = Counter32
_AlFtpClientStatsBadFileXfers_Object = MibScalar
alFtpClientStatsBadFileXfers = _AlFtpClientStatsBadFileXfers_Object(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 2, 12, 2, 8),
    _AlFtpClientStatsBadFileXfers_Type()
)
alFtpClientStatsBadFileXfers.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    alFtpClientStatsBadFileXfers.setStatus("current")
if mibBuilder.loadTexts:
    alFtpClientStatsBadFileXfers.setDescription("The numner of unsuccessful FTP client file transfers since boot.")
_AlFtpClientStatsAsciiXfers_Type = Counter32
_AlFtpClientStatsAsciiXfers_Object = MibScalar
alFtpClientStatsAsciiXfers = _AlFtpClientStatsAsciiXfers_Object(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 2, 12, 2, 9),
    _AlFtpClientStatsAsciiXfers_Type()
)
alFtpClientStatsAsciiXfers.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    alFtpClientStatsAsciiXfers.setStatus("current")
if mibBuilder.loadTexts:
    alFtpClientStatsAsciiXfers.setDescription("The total number of FTP client ASCII mode transfers since boot.")
_AlFtpClientStatsBinaryXfers_Type = Counter32
_AlFtpClientStatsBinaryXfers_Object = MibScalar
alFtpClientStatsBinaryXfers = _AlFtpClientStatsBinaryXfers_Object(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 2, 12, 2, 10),
    _AlFtpClientStatsBinaryXfers_Type()
)
alFtpClientStatsBinaryXfers.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    alFtpClientStatsBinaryXfers.setStatus("current")
if mibBuilder.loadTexts:
    alFtpClientStatsBinaryXfers.setDescription("The total number of FTP client BINARY mode transfers since boot.")
_AlFtpClientStatsOctetsXmit_Type = Counter32
_AlFtpClientStatsOctetsXmit_Object = MibScalar
alFtpClientStatsOctetsXmit = _AlFtpClientStatsOctetsXmit_Object(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 2, 12, 2, 11),
    _AlFtpClientStatsOctetsXmit_Type()
)
alFtpClientStatsOctetsXmit.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    alFtpClientStatsOctetsXmit.setStatus("current")
if mibBuilder.loadTexts:
    alFtpClientStatsOctetsXmit.setDescription("The total number bytes transmitted by the FTP client since boot.")
_AlFtpClientStatsOctetsRecv_Type = Counter32
_AlFtpClientStatsOctetsRecv_Object = MibScalar
alFtpClientStatsOctetsRecv = _AlFtpClientStatsOctetsRecv_Object(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 2, 12, 2, 12),
    _AlFtpClientStatsOctetsRecv_Type()
)
alFtpClientStatsOctetsRecv.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    alFtpClientStatsOctetsRecv.setStatus("current")
if mibBuilder.loadTexts:
    alFtpClientStatsOctetsRecv.setDescription("The total number bytes received by the FTP client since boot.")
_AlFtpClientStatsTimeouts_Type = Counter32
_AlFtpClientStatsTimeouts_Object = MibScalar
alFtpClientStatsTimeouts = _AlFtpClientStatsTimeouts_Object(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 2, 12, 2, 13),
    _AlFtpClientStatsTimeouts_Type()
)
alFtpClientStatsTimeouts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    alFtpClientStatsTimeouts.setStatus("current")
if mibBuilder.loadTexts:
    alFtpClientStatsTimeouts.setDescription("The total number of FTP client command/response timeouts since boot.")

# Managed Objects groups

altigaFtpStatsGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 1, 1, 12, 2)
)
altigaFtpStatsGroup.setObjects(
      *(("ALTIGA-FTP-STATS-MIB", "alFtpClientStatsMaxSess"),
        ("ALTIGA-FTP-STATS-MIB", "alFtpClientStatsTotalSess"),
        ("ALTIGA-FTP-STATS-MIB", "alFtpClientStatsGoodConns"),
        ("ALTIGA-FTP-STATS-MIB", "alFtpClientStatsBadConns"),
        ("ALTIGA-FTP-STATS-MIB", "alFtpClientStatsGoodDataConns"),
        ("ALTIGA-FTP-STATS-MIB", "alFtpClientStatsBadDataConns"),
        ("ALTIGA-FTP-STATS-MIB", "alFtpClientStatsGoodFileXfers"),
        ("ALTIGA-FTP-STATS-MIB", "alFtpClientStatsBadFileXfers"),
        ("ALTIGA-FTP-STATS-MIB", "alFtpClientStatsAsciiXfers"),
        ("ALTIGA-FTP-STATS-MIB", "alFtpClientStatsBinaryXfers"),
        ("ALTIGA-FTP-STATS-MIB", "alFtpClientStatsOctetsXmit"),
        ("ALTIGA-FTP-STATS-MIB", "alFtpClientStatsOctetsRecv"),
        ("ALTIGA-FTP-STATS-MIB", "alFtpClientStatsTimeouts"))
)
if mibBuilder.loadTexts:
    altigaFtpStatsGroup.setStatus("current")
if mibBuilder.loadTexts:
    altigaFtpStatsGroup.setDescription("The objects for Ftp statistics.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

altigaFtpStatsMibCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 3076, 1, 1, 17, 2, 1, 1, 1)
)
altigaFtpStatsMibCompliance.setObjects(
    ("ALTIGA-FTP-STATS-MIB", "altigaFtpStatsGroup")
)
if mibBuilder.loadTexts:
    altigaFtpStatsMibCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    altigaFtpStatsMibCompliance.setDescription("The compliance statement for agents which implement the Altiga FTP Statistics MIB.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "ALTIGA-FTP-STATS-MIB",
    **{"altigaFtpStatsMibModule": altigaFtpStatsMibModule,
       "altigaFtpStatsMibConformance": altigaFtpStatsMibConformance,
       "altigaFtpStatsMibCompliances": altigaFtpStatsMibCompliances,
       "altigaFtpStatsMibCompliance": altigaFtpStatsMibCompliance,
       "altigaFtpStatsGroup": altigaFtpStatsGroup,
       "alStatsFtpServerGlobal": alStatsFtpServerGlobal,
       "alStatsFtpClientGlobal": alStatsFtpClientGlobal,
       "alFtpClientStatsMaxSess": alFtpClientStatsMaxSess,
       "alFtpClientStatsTotalSess": alFtpClientStatsTotalSess,
       "alFtpClientStatsGoodConns": alFtpClientStatsGoodConns,
       "alFtpClientStatsBadConns": alFtpClientStatsBadConns,
       "alFtpClientStatsGoodDataConns": alFtpClientStatsGoodDataConns,
       "alFtpClientStatsBadDataConns": alFtpClientStatsBadDataConns,
       "alFtpClientStatsGoodFileXfers": alFtpClientStatsGoodFileXfers,
       "alFtpClientStatsBadFileXfers": alFtpClientStatsBadFileXfers,
       "alFtpClientStatsAsciiXfers": alFtpClientStatsAsciiXfers,
       "alFtpClientStatsBinaryXfers": alFtpClientStatsBinaryXfers,
       "alFtpClientStatsOctetsXmit": alFtpClientStatsOctetsXmit,
       "alFtpClientStatsOctetsRecv": alFtpClientStatsOctetsRecv,
       "alFtpClientStatsTimeouts": alFtpClientStatsTimeouts}
)
