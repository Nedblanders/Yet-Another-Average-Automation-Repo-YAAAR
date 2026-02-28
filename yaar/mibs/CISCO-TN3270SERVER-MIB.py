# SNMP MIB module (CISCO-TN3270SERVER-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-TN3270SERVER-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 19:09:39 2026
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
 MacAddress,
 PhysAddress,
 TextualConvention,
 TimeStamp,
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "MacAddress",
    "PhysAddress",
    "TextualConvention",
    "TimeStamp",
    "TruthValue")


# MODULE-IDENTITY

ciscoTn3270ServerMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 54)
)
if mibBuilder.loadTexts:
    ciscoTn3270ServerMIB.setRevisions(
        ("1997-01-22 00:00",
         "1996-09-12 00:00")
    )
if mibBuilder.loadTexts:
    ciscoTn3270ServerMIB.setLastUpdated("9701220000Z")
if mibBuilder.loadTexts:
    ciscoTn3270ServerMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoTn3270ServerMIB.setContactInfo(" Cisco Systems Customer Service Postal: 170 W. Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS e-mail: cs-tn3270@cisco.com")
if mibBuilder.loadTexts:
    ciscoTn3270ServerMIB.setDescription("The MIB module for TN3270 Server. MIB description The PU and LU MIB are defined in RFC 1666. This MIB provides additional information on IP and LU mapping. The following entities are managed: 1) TN3270S Global 2) TN3270S Stats on Listen IP/Port basis 3) TN3270S PU 4) TN3270S IP to LU Mapping 5) TN3270S LU to IP Mapping ")


# Types definitions


# TEXTUAL-CONVENTIONS



class Tn3270sUnsigned32(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )

    if mibBuilder.loadTexts:
        description = "Unsigned32 definition. To be replaced by Unsigned32 from SNMPv2-SMI when its implememted."


class Tn3270sTCPPort(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )

    if mibBuilder.loadTexts:
        description = "A range for tn3270 port addresses."


class Tn3270sPUIndex(Tn3270sUnsigned32):
    status = "current"
    if mibBuilder.loadTexts:
        description = "Address range for a PU."


class Tn3270sLUIndex(Tn3270sUnsigned32):
    status = "current"
    if mibBuilder.loadTexts:
        description = "Address range for a LU."


class Tn3270sCpuCard(DisplayString):
    status = "current"
    subtypeSpec = DisplayString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(10, 16),
    )

    if mibBuilder.loadTexts:
        description = "The identity of the board running the server. The values are as follows: 'CIP slot <number>' 'ECPA bay <number>' 'PCPA bay <number>' where number is a positive integer indicating the location on the platform the card is installed in."


# MIB Managed Objects in the order of their OIDs

_Tn3270sObjects_ObjectIdentity = ObjectIdentity
tn3270sObjects = _Tn3270sObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 54, 1)
)
_Tn3270sGlobal_ObjectIdentity = ObjectIdentity
tn3270sGlobal = _Tn3270sGlobal_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 54, 1, 1)
)
_Tn3270sGlobalTable_Object = MibTable
tn3270sGlobalTable = _Tn3270sGlobalTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 54, 1, 1, 1)
)
if mibBuilder.loadTexts:
    tn3270sGlobalTable.setStatus("current")
if mibBuilder.loadTexts:
    tn3270sGlobalTable.setDescription("A list of TN3270 server and DLUR global information.")
_Tn3270sGlobalEntry_Object = MibTableRow
tn3270sGlobalEntry = _Tn3270sGlobalEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 54, 1, 1, 1, 1)
)
tn3270sGlobalEntry.setIndexNames(
    (0, "CISCO-TN3270SERVER-MIB", "tn3270sIndex"),
)
if mibBuilder.loadTexts:
    tn3270sGlobalEntry.setStatus("current")
if mibBuilder.loadTexts:
    tn3270sGlobalEntry.setDescription("Parameters values for a group.")
_Tn3270sIndex_Type = Tn3270sUnsigned32
_Tn3270sIndex_Object = MibTableColumn
tn3270sIndex = _Tn3270sIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 54, 1, 1, 1, 1, 1),
    _Tn3270sIndex_Type()
)
tn3270sIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    tn3270sIndex.setStatus("current")
if mibBuilder.loadTexts:
    tn3270sIndex.setDescription("Index used to uniquely identify each tn3270 server instance. This index value shall not be reused when the server is shut down and a new instance invoked.")
_Tn3270sCpuCard_Type = Tn3270sCpuCard
_Tn3270sCpuCard_Object = MibTableColumn
tn3270sCpuCard = _Tn3270sCpuCard_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 54, 1, 1, 1, 1, 2),
    _Tn3270sCpuCard_Type()
)
tn3270sCpuCard.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    tn3270sCpuCard.setStatus("current")
if mibBuilder.loadTexts:
    tn3270sCpuCard.setDescription("The identity of the board running the server.")


class _Tn3270sMaxLus_Type(Tn3270sUnsigned32):
    """Custom type tn3270sMaxLus based on Tn3270sUnsigned32"""
    subtypeSpec = Tn3270sUnsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65535),
    )


_Tn3270sMaxLus_Type.__name__ = "Tn3270sUnsigned32"
_Tn3270sMaxLus_Object = MibTableColumn
tn3270sMaxLus = _Tn3270sMaxLus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 54, 1, 1, 1, 1, 3),
    _Tn3270sMaxLus_Type()
)
tn3270sMaxLus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    tn3270sMaxLus.setStatus("current")
if mibBuilder.loadTexts:
    tn3270sMaxLus.setDescription("The maximum number of LUs supported by the server.")


class _Tn3270sLusInUse_Type(Gauge32):
    """Custom type tn3270sLusInUse based on Gauge32"""
    subtypeSpec = Gauge32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_Tn3270sLusInUse_Type.__name__ = "Gauge32"
_Tn3270sLusInUse_Object = MibTableColumn
tn3270sLusInUse = _Tn3270sLusInUse_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 54, 1, 1, 1, 1, 4),
    _Tn3270sLusInUse_Type()
)
tn3270sLusInUse.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    tn3270sLusInUse.setStatus("current")
if mibBuilder.loadTexts:
    tn3270sLusInUse.setDescription("The number of LUs currently in use on the server.")
_Tn3270sStartupTime_Type = TimeStamp
_Tn3270sStartupTime_Object = MibTableColumn
tn3270sStartupTime = _Tn3270sStartupTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 54, 1, 1, 1, 1, 5),
    _Tn3270sStartupTime_Type()
)
tn3270sStartupTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    tn3270sStartupTime.setStatus("current")
if mibBuilder.loadTexts:
    tn3270sStartupTime.setDescription("The timestamp when the tn3270 server started.")
_Tn3270sGlobalTcpPort_Type = Tn3270sTCPPort
_Tn3270sGlobalTcpPort_Object = MibTableColumn
tn3270sGlobalTcpPort = _Tn3270sGlobalTcpPort_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 54, 1, 1, 1, 1, 6),
    _Tn3270sGlobalTcpPort_Type()
)
tn3270sGlobalTcpPort.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    tn3270sGlobalTcpPort.setStatus("current")
if mibBuilder.loadTexts:
    tn3270sGlobalTcpPort.setDescription("The default TCP port of this TN3270 Server, which is inherited by the PU if it doesn't have the TCP port explicitly defined in the router configuration for this PU.")


class _Tn3270sGlobalIdleTimeout_Type(Integer32):
    """Custom type tn3270sGlobalIdleTimeout based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65534),
    )


_Tn3270sGlobalIdleTimeout_Type.__name__ = "Integer32"
_Tn3270sGlobalIdleTimeout_Object = MibTableColumn
tn3270sGlobalIdleTimeout = _Tn3270sGlobalIdleTimeout_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 54, 1, 1, 1, 1, 7),
    _Tn3270sGlobalIdleTimeout_Type()
)
tn3270sGlobalIdleTimeout.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    tn3270sGlobalIdleTimeout.setStatus("current")
if mibBuilder.loadTexts:
    tn3270sGlobalIdleTimeout.setUnits("seconds")
if mibBuilder.loadTexts:
    tn3270sGlobalIdleTimeout.setDescription("The number of seconds of LU inactivity (from either host or client) before the TN3270 session is disconnected. Zero seconds means that LU sessions, by default, will not be disconnected when inactive, regardless of the amount of idle time spent.")


class _Tn3270sGlobalKeepAlive_Type(Integer32):
    """Custom type tn3270sGlobalKeepAlive based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65534),
    )


_Tn3270sGlobalKeepAlive_Type.__name__ = "Integer32"
_Tn3270sGlobalKeepAlive_Object = MibTableColumn
tn3270sGlobalKeepAlive = _Tn3270sGlobalKeepAlive_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 54, 1, 1, 1, 1, 8),
    _Tn3270sGlobalKeepAlive_Type()
)
tn3270sGlobalKeepAlive.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    tn3270sGlobalKeepAlive.setStatus("current")
if mibBuilder.loadTexts:
    tn3270sGlobalKeepAlive.setUnits("seconds")
if mibBuilder.loadTexts:
    tn3270sGlobalKeepAlive.setDescription("The number of seconds of inactivity from client side which the TN3270 Server allows to elapse before sending DO-TIMING-MARK to the TN3270 client. If the client does not reply within thirty minutes of such a TIMING-MARK sending, the server disconnects the tn3270 session. Zero seconds indicates that no keepalives will be sent.")


class _Tn3270sGlobalUnbindAction_Type(Integer32):
    """Custom type tn3270sGlobalUnbindAction based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("keep", 1),
          ("disconnect", 2))
    )


_Tn3270sGlobalUnbindAction_Type.__name__ = "Integer32"
_Tn3270sGlobalUnbindAction_Object = MibTableColumn
tn3270sGlobalUnbindAction = _Tn3270sGlobalUnbindAction_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 54, 1, 1, 1, 1, 9),
    _Tn3270sGlobalUnbindAction_Type()
)
tn3270sGlobalUnbindAction.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    tn3270sGlobalUnbindAction.setStatus("current")
if mibBuilder.loadTexts:
    tn3270sGlobalUnbindAction.setDescription("This variable indicates whether or not a tn3270 session will be disconnected upon UNBIND. keep indicates that no automatic disconnect will be made by the server upon receipt of an UNBIND. disconnect indicates that the session will be disconnected upon receipt of an UNBIND.")


class _Tn3270sGlobalGenericPool_Type(Integer32):
    """Custom type tn3270sGlobalGenericPool based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("permit", 1),
          ("deny", 2))
    )


_Tn3270sGlobalGenericPool_Type.__name__ = "Integer32"
_Tn3270sGlobalGenericPool_Object = MibTableColumn
tn3270sGlobalGenericPool = _Tn3270sGlobalGenericPool_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 54, 1, 1, 1, 1, 10),
    _Tn3270sGlobalGenericPool_Type()
)
tn3270sGlobalGenericPool.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    tn3270sGlobalGenericPool.setStatus("current")
if mibBuilder.loadTexts:
    tn3270sGlobalGenericPool.setReference(" 'SNA Formats', publication number GA27-3136, IBM Corporation, 'APPN Dependent LU Requester Architecture Reference' Document Number: SV40-1010-01, IBM Corporation. ")
if mibBuilder.loadTexts:
    tn3270sGlobalGenericPool.setDescription("This variable indicates whether or not leftover LUs will be made available to tn3270 sessions which do not request a specific LU or LU pool. A 'leftover' LU is defined as one for which all of the following conditions hold true: .the SSCP did not send an ACTLU during PU startup; and .the PU controlling the LU is capable of carrying PSID vectors on NMVT messages(thus allowing DDDLU operation for that LU). deny indicates that the leftover LUs should not be given to a generic pool (ie, the PU is not automatically fully populated with 255 LOCADDR definitions); permit indicates leftover LUs should be made available to tn3270 users wanting 'generic' sessions. All LUs in the generic pool are (by definition) Dynamic Definition of Dependant (DDDLU) capable.")
_Tn3270sTimingMarkSupported_Type = TruthValue
_Tn3270sTimingMarkSupported_Object = MibTableColumn
tn3270sTimingMarkSupported = _Tn3270sTimingMarkSupported_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 54, 1, 1, 1, 1, 11),
    _Tn3270sTimingMarkSupported_Type()
)
tn3270sTimingMarkSupported.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    tn3270sTimingMarkSupported.setStatus("current")
if mibBuilder.loadTexts:
    tn3270sTimingMarkSupported.setDescription("This variable indicates whether to send a timing mark to solicit a response before sending a response to the host. true indicates that a timing mark is sent, false indicates that it is not sent. By using timing mark, an application can determine the response time from the client. Some existing clients do not implement the timing mark correctly and will not work with this server if this parameter is set to true ")
_Tn3270sRunningTime_Type = Tn3270sUnsigned32
_Tn3270sRunningTime_Object = MibTableColumn
tn3270sRunningTime = _Tn3270sRunningTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 54, 1, 1, 1, 1, 12),
    _Tn3270sRunningTime_Type()
)
tn3270sRunningTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    tn3270sRunningTime.setStatus("current")
if mibBuilder.loadTexts:
    tn3270sRunningTime.setUnits("seconds")
if mibBuilder.loadTexts:
    tn3270sRunningTime.setDescription("Total time elapsed since start of tn3270 server.")
_Tn3270sStats_ObjectIdentity = ObjectIdentity
tn3270sStats = _Tn3270sStats_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 54, 1, 2)
)
_Tn3270sStatsTable_Object = MibTable
tn3270sStatsTable = _Tn3270sStatsTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 54, 1, 2, 1)
)
if mibBuilder.loadTexts:
    tn3270sStatsTable.setStatus("current")
if mibBuilder.loadTexts:
    tn3270sStatsTable.setDescription("A list of statistics for each TN3270 Server Listening IP/Port pair.")
_Tn3270sStatsEntry_Object = MibTableRow
tn3270sStatsEntry = _Tn3270sStatsEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 54, 1, 2, 1, 1)
)
tn3270sStatsEntry.setIndexNames(
    (0, "CISCO-TN3270SERVER-MIB", "tn3270sIndex"),
    (0, "CISCO-TN3270SERVER-MIB", "tn3270sStatsServerAddr"),
    (0, "CISCO-TN3270SERVER-MIB", "tn3270sStatsServerTcpPort"),
)
if mibBuilder.loadTexts:
    tn3270sStatsEntry.setStatus("current")
if mibBuilder.loadTexts:
    tn3270sStatsEntry.setDescription("The entry contains parameters which describe the statistics of the ip stacks.")
_Tn3270sStatsServerAddr_Type = IpAddress
_Tn3270sStatsServerAddr_Object = MibTableColumn
tn3270sStatsServerAddr = _Tn3270sStatsServerAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 54, 1, 2, 1, 1, 1),
    _Tn3270sStatsServerAddr_Type()
)
tn3270sStatsServerAddr.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    tn3270sStatsServerAddr.setStatus("current")
if mibBuilder.loadTexts:
    tn3270sStatsServerAddr.setDescription("The ip address of this TN3270 Server Listen endpoint.")
_Tn3270sStatsServerTcpPort_Type = Tn3270sTCPPort
_Tn3270sStatsServerTcpPort_Object = MibTableColumn
tn3270sStatsServerTcpPort = _Tn3270sStatsServerTcpPort_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 54, 1, 2, 1, 1, 2),
    _Tn3270sStatsServerTcpPort_Type()
)
tn3270sStatsServerTcpPort.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    tn3270sStatsServerTcpPort.setStatus("current")
if mibBuilder.loadTexts:
    tn3270sStatsServerTcpPort.setDescription("The TCP port in this TN3270 Server Listen endpoint.")
_Tn3270sStatsMaxSess_Type = Gauge32
_Tn3270sStatsMaxSess_Object = MibTableColumn
tn3270sStatsMaxSess = _Tn3270sStatsMaxSess_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 54, 1, 2, 1, 1, 3),
    _Tn3270sStatsMaxSess_Type()
)
tn3270sStatsMaxSess.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    tn3270sStatsMaxSess.setStatus("current")
if mibBuilder.loadTexts:
    tn3270sStatsMaxSess.setDescription("Number of Tn3270 sessions configured which are available to be used by tn3270 clients.")
_Tn3270sStatsSpareSess_Type = Gauge32
_Tn3270sStatsSpareSess_Object = MibTableColumn
tn3270sStatsSpareSess = _Tn3270sStatsSpareSess_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 54, 1, 2, 1, 1, 4),
    _Tn3270sStatsSpareSess_Type()
)
tn3270sStatsSpareSess.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    tn3270sStatsSpareSess.setStatus("current")
if mibBuilder.loadTexts:
    tn3270sStatsSpareSess.setDescription("Spare number of TN3270 sessions available for connect at query time.")
_Tn3270sStatsConnectsIn_Type = Counter32
_Tn3270sStatsConnectsIn_Object = MibTableColumn
tn3270sStatsConnectsIn = _Tn3270sStatsConnectsIn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 54, 1, 2, 1, 1, 5),
    _Tn3270sStatsConnectsIn_Type()
)
tn3270sStatsConnectsIn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    tn3270sStatsConnectsIn.setStatus("current")
if mibBuilder.loadTexts:
    tn3270sStatsConnectsIn.setDescription("Total number of TN3270 session connects-in received.")
_Tn3270sStatsDisconnects_Type = Counter32
_Tn3270sStatsDisconnects_Object = MibTableColumn
tn3270sStatsDisconnects = _Tn3270sStatsDisconnects_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 54, 1, 2, 1, 1, 6),
    _Tn3270sStatsDisconnects_Type()
)
tn3270sStatsDisconnects.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    tn3270sStatsDisconnects.setStatus("current")
if mibBuilder.loadTexts:
    tn3270sStatsDisconnects.setDescription("Total number of TN3270 sessions disconnected.")
_Tn3270sStatsTN3270ConnectsFailed_Type = Counter32
_Tn3270sStatsTN3270ConnectsFailed_Object = MibTableColumn
tn3270sStatsTN3270ConnectsFailed = _Tn3270sStatsTN3270ConnectsFailed_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 54, 1, 2, 1, 1, 7),
    _Tn3270sStatsTN3270ConnectsFailed_Type()
)
tn3270sStatsTN3270ConnectsFailed.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    tn3270sStatsTN3270ConnectsFailed.setStatus("current")
if mibBuilder.loadTexts:
    tn3270sStatsTN3270ConnectsFailed.setDescription("Total number of attempted sessions which failed to negotiate TN3270/E or were rejected by control point.")
_Tn3270sStatsInboundChains_Type = Counter32
_Tn3270sStatsInboundChains_Object = MibTableColumn
tn3270sStatsInboundChains = _Tn3270sStatsInboundChains_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 54, 1, 2, 1, 1, 8),
    _Tn3270sStatsInboundChains_Type()
)
tn3270sStatsInboundChains.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    tn3270sStatsInboundChains.setStatus("current")
if mibBuilder.loadTexts:
    tn3270sStatsInboundChains.setDescription("Total number of inbound(from client to host) RU chains (identified by end of record (EOR)) processed. Since every inbound RU chain is accompanied by client giving host the direction(CD), it is also a count of number of client transactions.")
_Tn3270sStatsOutboundChains_Type = Counter32
_Tn3270sStatsOutboundChains_Object = MibTableColumn
tn3270sStatsOutboundChains = _Tn3270sStatsOutboundChains_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 54, 1, 2, 1, 1, 9),
    _Tn3270sStatsOutboundChains_Type()
)
tn3270sStatsOutboundChains.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    tn3270sStatsOutboundChains.setStatus("current")
if mibBuilder.loadTexts:
    tn3270sStatsOutboundChains.setDescription("Total number of Outbound(from host to client) RU Chains (identified by EOR) processed.")
_Tn3270sStatsSampledHostResponses_Type = Counter32
_Tn3270sStatsSampledHostResponses_Object = MibTableColumn
tn3270sStatsSampledHostResponses = _Tn3270sStatsSampledHostResponses_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 54, 1, 2, 1, 1, 10),
    _Tn3270sStatsSampledHostResponses_Type()
)
tn3270sStatsSampledHostResponses.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    tn3270sStatsSampledHostResponses.setStatus("current")
if mibBuilder.loadTexts:
    tn3270sStatsSampledHostResponses.setDescription("Total number of Sampled Inbound Transactions (identified by EOR) on which response time is computed since restart of last listen on ServerAddress/TcpPort. Counters get reset at that point.")
_Tn3270sStatsNetSampledHostResponseTime_Type = Tn3270sUnsigned32
_Tn3270sStatsNetSampledHostResponseTime_Object = MibTableColumn
tn3270sStatsNetSampledHostResponseTime = _Tn3270sStatsNetSampledHostResponseTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 54, 1, 2, 1, 1, 11),
    _Tn3270sStatsNetSampledHostResponseTime_Type()
)
tn3270sStatsNetSampledHostResponseTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    tn3270sStatsNetSampledHostResponseTime.setStatus("current")
if mibBuilder.loadTexts:
    tn3270sStatsNetSampledHostResponseTime.setUnits("10milliseconds")
if mibBuilder.loadTexts:
    tn3270sStatsNetSampledHostResponseTime.setDescription("Total response time for all sampled inbound transactions for which response time is computed. Response time is the time difference between receiving EOR from the client, and receiving the response from the host. Note that the average response time is given by this object divided by tn3270sStatsSampledHostResponses.")
_Tn3270sStatsSampledClientResponses_Type = Counter32
_Tn3270sStatsSampledClientResponses_Object = MibTableColumn
tn3270sStatsSampledClientResponses = _Tn3270sStatsSampledClientResponses_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 54, 1, 2, 1, 1, 12),
    _Tn3270sStatsSampledClientResponses_Type()
)
tn3270sStatsSampledClientResponses.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    tn3270sStatsSampledClientResponses.setStatus("current")
if mibBuilder.loadTexts:
    tn3270sStatsSampledClientResponses.setDescription("Total number of sampled outbound timing marks on which response time computed.")
_Tn3270sStatsNetSampledClientResponseTime_Type = Tn3270sUnsigned32
_Tn3270sStatsNetSampledClientResponseTime_Object = MibTableColumn
tn3270sStatsNetSampledClientResponseTime = _Tn3270sStatsNetSampledClientResponseTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 54, 1, 2, 1, 1, 13),
    _Tn3270sStatsNetSampledClientResponseTime_Type()
)
tn3270sStatsNetSampledClientResponseTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    tn3270sStatsNetSampledClientResponseTime.setStatus("current")
if mibBuilder.loadTexts:
    tn3270sStatsNetSampledClientResponseTime.setUnits("10milliseconds")
if mibBuilder.loadTexts:
    tn3270sStatsNetSampledClientResponseTime.setDescription("Total response time for all sampled timing marks on which response time is computed. Response time is the time diference between sending the timeing mark to the client and receiving the response from the client. Note that this is only valid if timeing mark is configured. Note that the average outbound response time is given by this object divided by tn3270sStatsSampledClientResponses.")
_Tn3270sPu_ObjectIdentity = ObjectIdentity
tn3270sPu = _Tn3270sPu_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 54, 1, 3)
)
_Tn3270sPuTable_Object = MibTable
tn3270sPuTable = _Tn3270sPuTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 54, 1, 3, 1)
)
if mibBuilder.loadTexts:
    tn3270sPuTable.setStatus("current")
if mibBuilder.loadTexts:
    tn3270sPuTable.setDescription("This table contains objects which describe the PU configuration parameters not defined in the NAU mib, APPN mib or DLUR mib")
_Tn3270sPuEntry_Object = MibTableRow
tn3270sPuEntry = _Tn3270sPuEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 54, 1, 3, 1, 1)
)
tn3270sPuEntry.setIndexNames(
    (0, "CISCO-TN3270SERVER-MIB", "tn3270sIndex"),
    (0, "CISCO-TN3270SERVER-MIB", "tn3270sPuIndex"),
)
if mibBuilder.loadTexts:
    tn3270sPuEntry.setStatus("current")
if mibBuilder.loadTexts:
    tn3270sPuEntry.setDescription("A list of TN3270 server PU parameters")
_Tn3270sPuIndex_Type = Tn3270sPUIndex
_Tn3270sPuIndex_Object = MibTableColumn
tn3270sPuIndex = _Tn3270sPuIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 54, 1, 3, 1, 1, 1),
    _Tn3270sPuIndex_Type()
)
tn3270sPuIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    tn3270sPuIndex.setStatus("current")
if mibBuilder.loadTexts:
    tn3270sPuIndex.setDescription("Index used to uniquely identify each Node instance. This is the same as snaNodeAdminIndex in the NAU MIB.")
_Tn3270sPuIpAddr_Type = IpAddress
_Tn3270sPuIpAddr_Object = MibTableColumn
tn3270sPuIpAddr = _Tn3270sPuIpAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 54, 1, 3, 1, 1, 2),
    _Tn3270sPuIpAddr_Type()
)
tn3270sPuIpAddr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    tn3270sPuIpAddr.setStatus("current")
if mibBuilder.loadTexts:
    tn3270sPuIpAddr.setDescription("The ip address of this TN3270 server.")
_Tn3270sPuTcpPort_Type = Tn3270sTCPPort
_Tn3270sPuTcpPort_Object = MibTableColumn
tn3270sPuTcpPort = _Tn3270sPuTcpPort_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 54, 1, 3, 1, 1, 3),
    _Tn3270sPuTcpPort_Type()
)
tn3270sPuTcpPort.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    tn3270sPuTcpPort.setStatus("current")
if mibBuilder.loadTexts:
    tn3270sPuTcpPort.setDescription("The TCP port of this TN3270 server telnet session.")


class _Tn3270sPuIdleTimeout_Type(Integer32):
    """Custom type tn3270sPuIdleTimeout based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_Tn3270sPuIdleTimeout_Type.__name__ = "Integer32"
_Tn3270sPuIdleTimeout_Object = MibTableColumn
tn3270sPuIdleTimeout = _Tn3270sPuIdleTimeout_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 54, 1, 3, 1, 1, 4),
    _Tn3270sPuIdleTimeout_Type()
)
tn3270sPuIdleTimeout.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    tn3270sPuIdleTimeout.setStatus("current")
if mibBuilder.loadTexts:
    tn3270sPuIdleTimeout.setDescription("The number of seconds of LU inactivity (from either host or client) before the TN3270 session is disconnected. Zero seconds means that LU sessions, by default, will not be disconnected when inactive, regardless of the amount of idle time spent. 65535 (not valid in server context) indicates that the idletime value should be taken from the server context.")


class _Tn3270sPuKeepAlive_Type(Integer32):
    """Custom type tn3270sPuKeepAlive based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_Tn3270sPuKeepAlive_Type.__name__ = "Integer32"
_Tn3270sPuKeepAlive_Object = MibTableColumn
tn3270sPuKeepAlive = _Tn3270sPuKeepAlive_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 54, 1, 3, 1, 1, 5),
    _Tn3270sPuKeepAlive_Type()
)
tn3270sPuKeepAlive.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    tn3270sPuKeepAlive.setStatus("current")
if mibBuilder.loadTexts:
    tn3270sPuKeepAlive.setDescription("The number of seconds of inactivity from client side which the TN3270 Server allows to elapse before sending DO-TIMING-MARK to the TN3270 client. If the client does not reply within thirty minutes of such a TIMING-MARK sending, the server disconnect the tn3270 session. Zero seconds indicates that no keepalives will be sent. 65535 (not valid in server context) indicates that the default keepalive value for an LU is taken from whatever value had been defined in the server context for this CIP card.")


class _Tn3270sPuUnbindAction_Type(Integer32):
    """Custom type tn3270sPuUnbindAction based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("keep", 1),
          ("disconnect", 2),
          ("inherit", 3))
    )


_Tn3270sPuUnbindAction_Type.__name__ = "Integer32"
_Tn3270sPuUnbindAction_Object = MibTableColumn
tn3270sPuUnbindAction = _Tn3270sPuUnbindAction_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 54, 1, 3, 1, 1, 6),
    _Tn3270sPuUnbindAction_Type()
)
tn3270sPuUnbindAction.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    tn3270sPuUnbindAction.setStatus("current")
if mibBuilder.loadTexts:
    tn3270sPuUnbindAction.setDescription("This variable indicates whether or not a tn3270 session will be disconnected upon UNBIND. keep indicates that no automatic disconnect will be made by the server upon receipt of an UNBIND. disconnect indicates that the session will be disconnected upon receipt of an UNBIND. inherit indicates that the default keepalive value of an LU is taken from whatever value had been defined in the server context for this CIP card.")


class _Tn3270sPuGenericPool_Type(Integer32):
    """Custom type tn3270sPuGenericPool based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("permit", 1),
          ("deny", 2),
          ("inherit", 3))
    )


_Tn3270sPuGenericPool_Type.__name__ = "Integer32"
_Tn3270sPuGenericPool_Object = MibTableColumn
tn3270sPuGenericPool = _Tn3270sPuGenericPool_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 54, 1, 3, 1, 1, 7),
    _Tn3270sPuGenericPool_Type()
)
tn3270sPuGenericPool.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    tn3270sPuGenericPool.setStatus("current")
if mibBuilder.loadTexts:
    tn3270sPuGenericPool.setDescription("This variable indicates whether or not leftover LUs will be made available to tn3270 sessions which do not request a specific LU or LU pool. A 'leftover' LU is defined as one for which all of the following conditions hold true: .the SSCP did not send an ACTLU during PU startup; and .the PU controlling the LU is capable of carrying PSID vectors on NMVT messages (thus allowing DDDLU operation for that LU). inherit indicates that the value of tn3270sPuGenericPool is to be the same as tn3270sGlobalGenericPool. deny indicates that the leftover LUs should not be given to a generic pool (ie, the PU is not automatically fully populated with 255 LOCADDR definitions); permit indicates leftover LUs should be made available to tn3270 users wanting 'generic' sessions. All LUs in the generic pool are (by definition) DDDLU capable.")


class _Tn3270sPuState_Type(Integer32):
    """Custom type tn3270sPuState based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4,
              5,
              6,
              7,
              8)
        )
    )
    namedValues = NamedValues(
        *(("shut", 1),
          ("reset", 2),
          ("inactive", 3),
          ("test", 4),
          ("xid", 5),
          ("pActpu", 6),
          ("active", 7),
          ("actBusy", 8))
    )


_Tn3270sPuState_Type.__name__ = "Integer32"
_Tn3270sPuState_Object = MibTableColumn
tn3270sPuState = _Tn3270sPuState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 54, 1, 3, 1, 1, 8),
    _Tn3270sPuState_Type()
)
tn3270sPuState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    tn3270sPuState.setStatus("current")
if mibBuilder.loadTexts:
    tn3270sPuState.setDescription("The value identifies the current PU state. This has a different meaning for direct or DLUR PU before the link station is established. For DLUR PU, the PU is in reset state, for direct PU, this will be either sending a TEST or XID shut (1) - The PU is configured but in shut state reset (2) - The link station of this PU is not active. inactive (3) - The PU is not activated and the link-station or DLUR state is unknown. test (4) - PU is sending a TEST to establish link. xid (5) - TEST is responded, XID is sent. pActpu (6) - The link station is up but no ACTPU is received. active (7) - ACTPU is received and acknowledged positively. actBusy (8) - Awaiting host to acknowledge the SSCP-PU data. ")


class _Tn3270sPuType_Type(Integer32):
    """Custom type tn3270sPuType based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("dlur", 1),
          ("direct", 2))
    )


_Tn3270sPuType_Type.__name__ = "Integer32"
_Tn3270sPuType_Object = MibTableColumn
tn3270sPuType = _Tn3270sPuType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 54, 1, 3, 1, 1, 9),
    _Tn3270sPuType_Type()
)
tn3270sPuType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    tn3270sPuType.setStatus("current")
if mibBuilder.loadTexts:
    tn3270sPuType.setDescription("This defines whether the connection to the host is via DLUR or direct link. If DLUR, LuSeed, lmac/sap, and rmac/sap in this table are undefined.")


class _Tn3270sPuLuSeed_Type(DisplayString):
    """Custom type tn3270sPuLuSeed based on DisplayString"""
    subtypeSpec = DisplayString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 6),
    )


_Tn3270sPuLuSeed_Type.__name__ = "DisplayString"
_Tn3270sPuLuSeed_Object = MibTableColumn
tn3270sPuLuSeed = _Tn3270sPuLuSeed_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 54, 1, 3, 1, 1, 10),
    _Tn3270sPuLuSeed_Type()
)
tn3270sPuLuSeed.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    tn3270sPuLuSeed.setStatus("current")
if mibBuilder.loadTexts:
    tn3270sPuLuSeed.setDescription("For Direct PU this defines the LU name prefix (LU seed) which is concatinated with the locaddr to form a unique name.")


class _Tn3270sLocalSapAddress_Type(Integer32):
    """Custom type tn3270sLocalSapAddress based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 254),
    )


_Tn3270sLocalSapAddress_Type.__name__ = "Integer32"
_Tn3270sLocalSapAddress_Object = MibTableColumn
tn3270sLocalSapAddress = _Tn3270sLocalSapAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 54, 1, 3, 1, 1, 11),
    _Tn3270sLocalSapAddress_Type()
)
tn3270sLocalSapAddress.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    tn3270sLocalSapAddress.setStatus("current")
if mibBuilder.loadTexts:
    tn3270sLocalSapAddress.setDescription("SAP address of the local direct node.")


class _Tn3270sRemoteSapAddress_Type(Integer32):
    """Custom type tn3270sRemoteSapAddress based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 254),
    )


_Tn3270sRemoteSapAddress_Type.__name__ = "Integer32"
_Tn3270sRemoteSapAddress_Object = MibTableColumn
tn3270sRemoteSapAddress = _Tn3270sRemoteSapAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 54, 1, 3, 1, 1, 12),
    _Tn3270sRemoteSapAddress_Type()
)
tn3270sRemoteSapAddress.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    tn3270sRemoteSapAddress.setStatus("current")
if mibBuilder.loadTexts:
    tn3270sRemoteSapAddress.setDescription("SAP address of the remote node; valid for direct PU only.")
_Tn3270sRemoteMacAddress_Type = MacAddress
_Tn3270sRemoteMacAddress_Object = MibTableColumn
tn3270sRemoteMacAddress = _Tn3270sRemoteMacAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 54, 1, 3, 1, 1, 13),
    _Tn3270sRemoteMacAddress_Type()
)
tn3270sRemoteMacAddress.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    tn3270sRemoteMacAddress.setStatus("current")
if mibBuilder.loadTexts:
    tn3270sRemoteMacAddress.setDescription("MAC address of the remote node; valid for direct PU only.")


class _Tn3270sPuIpPrecedenceScreen_Type(Integer32):
    """Custom type tn3270sPuIpPrecedenceScreen based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 7),
    )


_Tn3270sPuIpPrecedenceScreen_Type.__name__ = "Integer32"
_Tn3270sPuIpPrecedenceScreen_Object = MibTableColumn
tn3270sPuIpPrecedenceScreen = _Tn3270sPuIpPrecedenceScreen_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 54, 1, 3, 1, 1, 14),
    _Tn3270sPuIpPrecedenceScreen_Type()
)
tn3270sPuIpPrecedenceScreen.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    tn3270sPuIpPrecedenceScreen.setStatus("current")
if mibBuilder.loadTexts:
    tn3270sPuIpPrecedenceScreen.setReference("RFC791, RFC1349")
if mibBuilder.loadTexts:
    tn3270sPuIpPrecedenceScreen.setDescription("The value of the PRECEDENCE field in the Type of Service octet in the IP header set by the TN3270 server for outbound IP packets destined to the TN3270 client screen. That is from the router to the TN3270 client screen.")


class _Tn3270sPuIpPrecedencePrinter_Type(Integer32):
    """Custom type tn3270sPuIpPrecedencePrinter based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 7),
    )


_Tn3270sPuIpPrecedencePrinter_Type.__name__ = "Integer32"
_Tn3270sPuIpPrecedencePrinter_Object = MibTableColumn
tn3270sPuIpPrecedencePrinter = _Tn3270sPuIpPrecedencePrinter_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 54, 1, 3, 1, 1, 15),
    _Tn3270sPuIpPrecedencePrinter_Type()
)
tn3270sPuIpPrecedencePrinter.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    tn3270sPuIpPrecedencePrinter.setStatus("current")
if mibBuilder.loadTexts:
    tn3270sPuIpPrecedencePrinter.setReference("RFC791, RFC1349")
if mibBuilder.loadTexts:
    tn3270sPuIpPrecedencePrinter.setDescription("The value of the PRECEDENCE field in the Type of Service octet in the IP header set by the TN3270 server for outbound IP packets destined to the TN3270 client printer. That is from the router to the TN3270 client printer.")


class _Tn3270sPuIpTosScreen_Type(Integer32):
    """Custom type tn3270sPuIpTosScreen based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 15),
    )


_Tn3270sPuIpTosScreen_Type.__name__ = "Integer32"
_Tn3270sPuIpTosScreen_Object = MibTableColumn
tn3270sPuIpTosScreen = _Tn3270sPuIpTosScreen_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 54, 1, 3, 1, 1, 16),
    _Tn3270sPuIpTosScreen_Type()
)
tn3270sPuIpTosScreen.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    tn3270sPuIpTosScreen.setStatus("current")
if mibBuilder.loadTexts:
    tn3270sPuIpTosScreen.setReference("RFC791, RFC1349")
if mibBuilder.loadTexts:
    tn3270sPuIpTosScreen.setDescription("The value of the TOS field in the Type of Service octet in the IP header set by the TN3270 server for outbound IP packets destined to the TN3270 client screen. That is from the router to the TN3270 client screen.")


class _Tn3270sPuIpTosPrinter_Type(Integer32):
    """Custom type tn3270sPuIpTosPrinter based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 15),
    )


_Tn3270sPuIpTosPrinter_Type.__name__ = "Integer32"
_Tn3270sPuIpTosPrinter_Object = MibTableColumn
tn3270sPuIpTosPrinter = _Tn3270sPuIpTosPrinter_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 54, 1, 3, 1, 1, 17),
    _Tn3270sPuIpTosPrinter_Type()
)
tn3270sPuIpTosPrinter.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    tn3270sPuIpTosPrinter.setStatus("current")
if mibBuilder.loadTexts:
    tn3270sPuIpTosPrinter.setReference("RFC791, RFC1349")
if mibBuilder.loadTexts:
    tn3270sPuIpTosPrinter.setDescription("The value of the TOS field in the Type of Service octet in the IP header set by the TN3270 server for outbound IP packets destined to the TN3270 client printer. That is from the router to the TN3270 client printer.")
_Tn3270sIp_ObjectIdentity = ObjectIdentity
tn3270sIp = _Tn3270sIp_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 54, 1, 4)
)
_Tn3270sIpTable_Object = MibTable
tn3270sIpTable = _Tn3270sIpTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 54, 1, 4, 1)
)
if mibBuilder.loadTexts:
    tn3270sIpTable.setStatus("current")
if mibBuilder.loadTexts:
    tn3270sIpTable.setDescription("A list of IP to LU mapping entries")
_Tn3270sIpEntry_Object = MibTableRow
tn3270sIpEntry = _Tn3270sIpEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 54, 1, 4, 1, 1)
)
tn3270sIpEntry.setIndexNames(
    (0, "CISCO-TN3270SERVER-MIB", "tn3270sIndex"),
    (0, "CISCO-TN3270SERVER-MIB", "tn3270sIpClientAddr"),
    (0, "CISCO-TN3270SERVER-MIB", "tn3270sIpClientTcpPort"),
)
if mibBuilder.loadTexts:
    tn3270sIpEntry.setStatus("current")
if mibBuilder.loadTexts:
    tn3270sIpEntry.setDescription("A list of entries to relate a client IP address to the LU")
_Tn3270sIpClientAddr_Type = IpAddress
_Tn3270sIpClientAddr_Object = MibTableColumn
tn3270sIpClientAddr = _Tn3270sIpClientAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 54, 1, 4, 1, 1, 1),
    _Tn3270sIpClientAddr_Type()
)
tn3270sIpClientAddr.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    tn3270sIpClientAddr.setStatus("current")
if mibBuilder.loadTexts:
    tn3270sIpClientAddr.setDescription("The ip address of the TN3270 client.")
_Tn3270sIpClientTcpPort_Type = Tn3270sTCPPort
_Tn3270sIpClientTcpPort_Object = MibTableColumn
tn3270sIpClientTcpPort = _Tn3270sIpClientTcpPort_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 54, 1, 4, 1, 1, 2),
    _Tn3270sIpClientTcpPort_Type()
)
tn3270sIpClientTcpPort.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    tn3270sIpClientTcpPort.setStatus("current")
if mibBuilder.loadTexts:
    tn3270sIpClientTcpPort.setDescription("The TCP port of the TN3270 client.")
_Tn3270sIpPuIndex_Type = Tn3270sPUIndex
_Tn3270sIpPuIndex_Object = MibTableColumn
tn3270sIpPuIndex = _Tn3270sIpPuIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 54, 1, 4, 1, 1, 3),
    _Tn3270sIpPuIndex_Type()
)
tn3270sIpPuIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    tn3270sIpPuIndex.setStatus("current")
if mibBuilder.loadTexts:
    tn3270sIpPuIndex.setDescription("The PU index associated with NAU and PU objects")
_Tn3270sIpLuIndex_Type = Tn3270sLUIndex
_Tn3270sIpLuIndex_Object = MibTableColumn
tn3270sIpLuIndex = _Tn3270sIpLuIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 54, 1, 4, 1, 1, 4),
    _Tn3270sIpLuIndex_Type()
)
tn3270sIpLuIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    tn3270sIpLuIndex.setStatus("current")
if mibBuilder.loadTexts:
    tn3270sIpLuIndex.setDescription("The LU index associated with NAU and LU objects.")
_Tn3270sLu_ObjectIdentity = ObjectIdentity
tn3270sLu = _Tn3270sLu_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 54, 1, 5)
)
_Tn3270sLuTable_Object = MibTable
tn3270sLuTable = _Tn3270sLuTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 54, 1, 5, 1)
)
if mibBuilder.loadTexts:
    tn3270sLuTable.setStatus("current")
if mibBuilder.loadTexts:
    tn3270sLuTable.setDescription("This helps map LU to client ip/port. Also it provides other useful parameters not available elsewhere.")
_Tn3270sLuEntry_Object = MibTableRow
tn3270sLuEntry = _Tn3270sLuEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 54, 1, 5, 1, 1)
)
tn3270sLuEntry.setIndexNames(
    (0, "CISCO-TN3270SERVER-MIB", "tn3270sIndex"),
    (0, "CISCO-TN3270SERVER-MIB", "tn3270sLuPuIndex"),
    (0, "CISCO-TN3270SERVER-MIB", "tn3270sLuIndex"),
)
if mibBuilder.loadTexts:
    tn3270sLuEntry.setStatus("current")
if mibBuilder.loadTexts:
    tn3270sLuEntry.setDescription("Parameters values for a group.")
_Tn3270sLuPuIndex_Type = Tn3270sPUIndex
_Tn3270sLuPuIndex_Object = MibTableColumn
tn3270sLuPuIndex = _Tn3270sLuPuIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 54, 1, 5, 1, 1, 1),
    _Tn3270sLuPuIndex_Type()
)
tn3270sLuPuIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    tn3270sLuPuIndex.setStatus("current")
if mibBuilder.loadTexts:
    tn3270sLuPuIndex.setDescription("Index used to uniquely identify each PU instance. This is the same as snaNodeAdminIndex in the NAU MIB.")
_Tn3270sLuIndex_Type = Tn3270sLUIndex
_Tn3270sLuIndex_Object = MibTableColumn
tn3270sLuIndex = _Tn3270sLuIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 54, 1, 5, 1, 1, 2),
    _Tn3270sLuIndex_Type()
)
tn3270sLuIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    tn3270sLuIndex.setStatus("current")
if mibBuilder.loadTexts:
    tn3270sLuIndex.setDescription("Index used to uniquely identify the LU instance within a PU. It is the locaddr. This is the same as snaLuAdminLuIndex in the NAU MIB.")
_Tn3270sLuClientAddr_Type = IpAddress
_Tn3270sLuClientAddr_Object = MibTableColumn
tn3270sLuClientAddr = _Tn3270sLuClientAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 54, 1, 5, 1, 1, 3),
    _Tn3270sLuClientAddr_Type()
)
tn3270sLuClientAddr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    tn3270sLuClientAddr.setStatus("current")
if mibBuilder.loadTexts:
    tn3270sLuClientAddr.setDescription("The ip address of the TN3270 client connected to this LU.")
_Tn3270sLuClientTcpPort_Type = Tn3270sTCPPort
_Tn3270sLuClientTcpPort_Object = MibTableColumn
tn3270sLuClientTcpPort = _Tn3270sLuClientTcpPort_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 54, 1, 5, 1, 1, 4),
    _Tn3270sLuClientTcpPort_Type()
)
tn3270sLuClientTcpPort.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    tn3270sLuClientTcpPort.setStatus("current")
if mibBuilder.loadTexts:
    tn3270sLuClientTcpPort.setDescription("The TCP port of the TN3270 client connected to this LU.")


class _Tn3270sLuTelnetType_Type(Integer32):
    """Custom type tn3270sLuTelnetType based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("tn3270", 1),
          ("tn3270e", 2),
          ("neverConnect", 3))
    )


_Tn3270sLuTelnetType_Type.__name__ = "Integer32"
_Tn3270sLuTelnetType_Object = MibTableColumn
tn3270sLuTelnetType = _Tn3270sLuTelnetType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 54, 1, 5, 1, 1, 5),
    _Tn3270sLuTelnetType_Type()
)
tn3270sLuTelnetType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    tn3270sLuTelnetType.setStatus("current")
if mibBuilder.loadTexts:
    tn3270sLuTelnetType.setDescription("This indicates whether the negotiated TN3270 session. TN3270, TN3270E or never connected.")


class _Tn3270sLuTermModel_Type(DisplayString):
    """Custom type tn3270sLuTermModel based on DisplayString"""
    subtypeSpec = DisplayString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 17),
    )


_Tn3270sLuTermModel_Type.__name__ = "DisplayString"
_Tn3270sLuTermModel_Object = MibTableColumn
tn3270sLuTermModel = _Tn3270sLuTermModel_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 54, 1, 5, 1, 1, 6),
    _Tn3270sLuTermModel_Type()
)
tn3270sLuTermModel.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    tn3270sLuTermModel.setStatus("current")
if mibBuilder.loadTexts:
    tn3270sLuTermModel.setReference("rfc1647")
if mibBuilder.loadTexts:
    tn3270sLuTermModel.setDescription("Terminal type or model number of the incoming TN3270 client.")


class _Tn3270sLuState_Type(Integer32):
    """Custom type tn3270sLuState based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4,
              5,
              6,
              7,
              8,
              9,
              10,
              11,
              12,
              13)
        )
    )
    namedValues = NamedValues(
        *(("inactive", 1),
          ("active", 2),
          ("pSdt", 3),
          ("actSession", 4),
          ("pActlu", 5),
          ("pNotifyAv", 6),
          ("pNotifyUa", 7),
          ("pReset", 8),
          ("pPsid", 9),
          ("pBind", 10),
          ("pUnbind", 11),
          ("unbindWt", 12),
          ("sdtWt", 13))
    )


_Tn3270sLuState_Type.__name__ = "Integer32"
_Tn3270sLuState_Object = MibTableColumn
tn3270sLuState = _Tn3270sLuState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 54, 1, 5, 1, 1, 7),
    _Tn3270sLuState_Type()
)
tn3270sLuState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    tn3270sLuState.setStatus("current")
if mibBuilder.loadTexts:
    tn3270sLuState.setDescription("The value identifies the current LU state. inactive (1) - LU didn't receive ACTLU. active (2) - LU received ACTLU and acknowledged positively. pSdt (3) - LU is bound but there is no SDT yet. act/session (4) - LU is bound and in session. pActlu (5) - telnet connects in and is awating for ACTLU. pNotifyAv (6) - awaiting host notify-available response. pNotifyUa (7) - awaiting host notify-unavailable response. pReset (8) - awaiting for a buffer to send DACTLU response. pPsid (9) - awaiting for NMVT Reply psid response. pBind (10) - awaiting for host to send bind. pUnbind (11) - awaiting host unbind response. unbindWt (12) - awaiting for client to acknowledge disconnection. sdtWt (13) - awaiting for client to acknowledge SDT ")


class _Tn3270sLuCurInbPacing_Type(Integer32):
    """Custom type tn3270sLuCurInbPacing based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 63),
    )


_Tn3270sLuCurInbPacing_Type.__name__ = "Integer32"
_Tn3270sLuCurInbPacing_Object = MibTableColumn
tn3270sLuCurInbPacing = _Tn3270sLuCurInbPacing_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 54, 1, 5, 1, 1, 8),
    _Tn3270sLuCurInbPacing_Type()
)
tn3270sLuCurInbPacing.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    tn3270sLuCurInbPacing.setStatus("current")
if mibBuilder.loadTexts:
    tn3270sLuCurInbPacing.setDescription("The number of inbound frames allowed to be sent to the host without receiving a pacing response from the host.")


class _Tn3270sLuCurInbQsize_Type(Integer32):
    """Custom type tn3270sLuCurInbQsize based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 63),
    )


_Tn3270sLuCurInbQsize_Type.__name__ = "Integer32"
_Tn3270sLuCurInbQsize_Object = MibTableColumn
tn3270sLuCurInbQsize = _Tn3270sLuCurInbQsize_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 54, 1, 5, 1, 1, 9),
    _Tn3270sLuCurInbQsize_Type()
)
tn3270sLuCurInbQsize.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    tn3270sLuCurInbQsize.setStatus("current")
if mibBuilder.loadTexts:
    tn3270sLuCurInbQsize.setDescription("After inbound pacing credit is exhausted, the inbound data is queued. This is the number of inbound frames queued waiting for host pacing response.")


class _Tn3270sLuCurOutQsize_Type(Integer32):
    """Custom type tn3270sLuCurOutQsize based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 63),
    )


_Tn3270sLuCurOutQsize_Type.__name__ = "Integer32"
_Tn3270sLuCurOutQsize_Object = MibTableColumn
tn3270sLuCurOutQsize = _Tn3270sLuCurOutQsize_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 54, 1, 5, 1, 1, 10),
    _Tn3270sLuCurOutQsize_Type()
)
tn3270sLuCurOutQsize.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    tn3270sLuCurOutQsize.setStatus("current")
if mibBuilder.loadTexts:
    tn3270sLuCurOutQsize.setDescription("The number of TCP packets in the server queued for transmission to the client")


class _Tn3270sLuIdleTime_Type(Integer32):
    """Custom type tn3270sLuIdleTime based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_Tn3270sLuIdleTime_Type.__name__ = "Integer32"
_Tn3270sLuIdleTime_Object = MibTableColumn
tn3270sLuIdleTime = _Tn3270sLuIdleTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 54, 1, 5, 1, 1, 11),
    _Tn3270sLuIdleTime_Type()
)
tn3270sLuIdleTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    tn3270sLuIdleTime.setStatus("current")
if mibBuilder.loadTexts:
    tn3270sLuIdleTime.setUnits("seconds")
if mibBuilder.loadTexts:
    tn3270sLuIdleTime.setDescription("Time since last activity was recorded on this LU.")


class _Tn3270sLuType_Type(Integer32):
    """Custom type tn3270sLuType based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("dynamic", 1),
          ("static", 2))
    )


_Tn3270sLuType_Type.__name__ = "Integer32"
_Tn3270sLuType_Object = MibTableColumn
tn3270sLuType = _Tn3270sLuType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 54, 1, 5, 1, 1, 12),
    _Tn3270sLuType_Type()
)
tn3270sLuType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    tn3270sLuType.setStatus("current")
if mibBuilder.loadTexts:
    tn3270sLuType.setDescription("This indicates whether LU is dynamic or static. dynamic (1) - LU is configured as DDDLU. static (2) - LU is configured as specific. Host will send ACTLU as soon as PU is active. ")


class _Tn3270sLuAppnLinkIndex_Type(DisplayString):
    """Custom type tn3270sLuAppnLinkIndex based on DisplayString"""
    subtypeSpec = DisplayString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 8),
    )


_Tn3270sLuAppnLinkIndex_Type.__name__ = "DisplayString"
_Tn3270sLuAppnLinkIndex_Object = MibTableColumn
tn3270sLuAppnLinkIndex = _Tn3270sLuAppnLinkIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 54, 1, 5, 1, 1, 13),
    _Tn3270sLuAppnLinkIndex_Type()
)
tn3270sLuAppnLinkIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    tn3270sLuAppnLinkIndex.setStatus("current")
if mibBuilder.loadTexts:
    tn3270sLuAppnLinkIndex.setDescription("This is the link index into APPN mib for link on which bind flowed; only valid for DLUR LU.")


class _Tn3270sLuLfsid_Type(Integer32):
    """Custom type tn3270sLuLfsid based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_Tn3270sLuLfsid_Type.__name__ = "Integer32"
_Tn3270sLuLfsid_Object = MibTableColumn
tn3270sLuLfsid = _Tn3270sLuLfsid_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 54, 1, 5, 1, 1, 14),
    _Tn3270sLuLfsid_Type()
)
tn3270sLuLfsid.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    tn3270sLuLfsid.setStatus("current")
if mibBuilder.loadTexts:
    tn3270sLuLfsid.setDescription("This is the session identifier on a PU 2.1 link.")
_Tn3270sLuLastEvent_Type = TimeStamp
_Tn3270sLuLastEvent_Object = MibTableColumn
tn3270sLuLastEvent = _Tn3270sLuLastEvent_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 54, 1, 5, 1, 1, 15),
    _Tn3270sLuLastEvent_Type()
)
tn3270sLuLastEvent.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    tn3270sLuLastEvent.setStatus("obsolete")
if mibBuilder.loadTexts:
    tn3270sLuLastEvent.setDescription("Time at which the last data was logged for this LU.")


class _Tn3270sLuEvents_Type(OctetString):
    """Custom type tn3270sLuEvents based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 16),
    )


_Tn3270sLuEvents_Type.__name__ = "OctetString"
_Tn3270sLuEvents_Object = MibTableColumn
tn3270sLuEvents = _Tn3270sLuEvents_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 54, 1, 5, 1, 1, 16),
    _Tn3270sLuEvents_Type()
)
tn3270sLuEvents.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    tn3270sLuEvents.setStatus("current")
if mibBuilder.loadTexts:
    tn3270sLuEvents.setDescription("An array of octets indicating the latest events which happened in this LU. Octet 1 is the most recent event, octet 2 the next most recent and so on. Although the maximum number of events kept is 16, the actual number of events kept may be lower than that. When more events are generated than are kept, the oldest ones are discarded. Events are encoded as: 1 inactivity timer expired. 2 dynamic timer expired, 3 actlu from host 4 bind from host 5 clear from host 6 dactlu from host 7 hierarchical reset from PU (warn actpu) 8 sdt from host 9 unbind from host 10 notify response from host 11 Reply psid negative response from host 12 Reply psid pos response from host 13 unbind response from host 14 hierarchical reset from pu 15 connect from client 16 disconnect from client 17 timing-mark response from client 18 flow control timer expired 19 negative response to host 20 negative response from host 21 data contention happened 22 no buffer to send response 23 receive a sna response while inbound ")
_Tn3270sLuNail_Type = TruthValue
_Tn3270sLuNail_Object = MibTableColumn
tn3270sLuNail = _Tn3270sLuNail_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 54, 1, 5, 1, 1, 17),
    _Tn3270sLuNail_Type()
)
tn3270sLuNail.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    tn3270sLuNail.setStatus("current")
if mibBuilder.loadTexts:
    tn3270sLuNail.setDescription("This variable indicates whether this LU has been configured (Nailed) for a specific TN3270 client. TRUE -> LU is nailed to the client IP address FALSE -> LU is not nailed to the client IP address ")
_Tn3270sPuNail_ObjectIdentity = ObjectIdentity
tn3270sPuNail = _Tn3270sPuNail_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 54, 1, 6)
)
_Tn3270sPuNailTable_Object = MibTable
tn3270sPuNailTable = _Tn3270sPuNailTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 54, 1, 6, 1)
)
if mibBuilder.loadTexts:
    tn3270sPuNailTable.setStatus("current")
if mibBuilder.loadTexts:
    tn3270sPuNailTable.setDescription("A list of reserved LUs and their associated IP addresses is represented here for the containing PU. Each LU is configured for a specific client IP address. This association between the LU and the client IP Address is called nailing. The client is said to be nailed to its LU and visa-versa. If the client IP address is known but the PU index is not known, a more efficient way to access this info is via tn3270sIpNailTable. ")
_Tn3270sPuNailEntry_Object = MibTableRow
tn3270sPuNailEntry = _Tn3270sPuNailEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 54, 1, 6, 1, 1)
)
tn3270sPuNailEntry.setIndexNames(
    (0, "CISCO-TN3270SERVER-MIB", "tn3270sIndex"),
    (0, "CISCO-TN3270SERVER-MIB", "tn3270sPuIndex"),
    (0, "CISCO-TN3270SERVER-MIB", "tn3270sPuNailClientIpAddr"),
    (0, "CISCO-TN3270SERVER-MIB", "tn3270sPuNailLuFirst"),
)
if mibBuilder.loadTexts:
    tn3270sPuNailEntry.setStatus("current")
if mibBuilder.loadTexts:
    tn3270sPuNailEntry.setDescription("A list of entries to relate a PU to nailed clients.This table contains the same info as tn3270sIpNailTable. The indices are ordered to facilitate access to the information when the PU index is known but not the client IP address. This is necessitated due to the potentially large number of rows in the table. ")
_Tn3270sPuNailClientIpAddr_Type = IpAddress
_Tn3270sPuNailClientIpAddr_Object = MibTableColumn
tn3270sPuNailClientIpAddr = _Tn3270sPuNailClientIpAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 54, 1, 6, 1, 1, 1),
    _Tn3270sPuNailClientIpAddr_Type()
)
tn3270sPuNailClientIpAddr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    tn3270sPuNailClientIpAddr.setStatus("current")
if mibBuilder.loadTexts:
    tn3270sPuNailClientIpAddr.setDescription("The IP address of the nailed TN3270 client.")
_Tn3270sPuNailClientIpMask_Type = IpAddress
_Tn3270sPuNailClientIpMask_Object = MibTableColumn
tn3270sPuNailClientIpMask = _Tn3270sPuNailClientIpMask_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 54, 1, 6, 1, 1, 2),
    _Tn3270sPuNailClientIpMask_Type()
)
tn3270sPuNailClientIpMask.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    tn3270sPuNailClientIpMask.setStatus("current")
if mibBuilder.loadTexts:
    tn3270sPuNailClientIpMask.setDescription("The subnet mask of the nailed TN3270 client.")


class _Tn3270sPuNailType_Type(Integer32):
    """Custom type tn3270sPuNailType based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("screen", 1),
          ("printer", 2))
    )


_Tn3270sPuNailType_Type.__name__ = "Integer32"
_Tn3270sPuNailType_Object = MibTableColumn
tn3270sPuNailType = _Tn3270sPuNailType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 54, 1, 6, 1, 1, 3),
    _Tn3270sPuNailType_Type()
)
tn3270sPuNailType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    tn3270sPuNailType.setStatus("current")
if mibBuilder.loadTexts:
    tn3270sPuNailType.setDescription("The nailing type configured for the range of LUs within this PU is either screen or printer. screen - The range of LUs will only be connected to TN3270 clients with a device type which is not 328*. If an LU is statically configured at the host, then it should be configured with a screen DLOGMOD definition. printer - The range of LUs will only be connected to TN3270 clients with device type which is 328*. If an LU is statically configured at the host, then it should be configured with a printer DLOGMOD definition. ")


class _Tn3270sPuNailLuFirst_Type(Integer32):
    """Custom type tn3270sPuNailLuFirst based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 255),
    )


_Tn3270sPuNailLuFirst_Type.__name__ = "Integer32"
_Tn3270sPuNailLuFirst_Object = MibTableColumn
tn3270sPuNailLuFirst = _Tn3270sPuNailLuFirst_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 54, 1, 6, 1, 1, 4),
    _Tn3270sPuNailLuFirst_Type()
)
tn3270sPuNailLuFirst.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    tn3270sPuNailLuFirst.setStatus("current")
if mibBuilder.loadTexts:
    tn3270sPuNailLuFirst.setDescription("The first LU in this range nailed to this client ip address.")


class _Tn3270sPuNailLuLast_Type(Integer32):
    """Custom type tn3270sPuNailLuLast based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 255),
    )


_Tn3270sPuNailLuLast_Type.__name__ = "Integer32"
_Tn3270sPuNailLuLast_Object = MibTableColumn
tn3270sPuNailLuLast = _Tn3270sPuNailLuLast_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 54, 1, 6, 1, 1, 5),
    _Tn3270sPuNailLuLast_Type()
)
tn3270sPuNailLuLast.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    tn3270sPuNailLuLast.setStatus("current")
if mibBuilder.loadTexts:
    tn3270sPuNailLuLast.setDescription("The last LU in this range nailed to this client ip address.")
_Tn3270sIpNail_ObjectIdentity = ObjectIdentity
tn3270sIpNail = _Tn3270sIpNail_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 54, 1, 7)
)
_Tn3270sIpNailTable_Object = MibTable
tn3270sIpNailTable = _Tn3270sIpNailTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 54, 1, 7, 1)
)
if mibBuilder.loadTexts:
    tn3270sIpNailTable.setStatus("current")
if mibBuilder.loadTexts:
    tn3270sIpNailTable.setDescription("A list of reserved LUs and their associated IP addresses is represented here for the containing PU. Each LU is configured for a specific client IP address. This association between the LU and the client IP Address is called nailing. The client is said to be nailed to its LU and visa-versa. If the PU index is known but the client IP address is not known, a more efficient way to access this info is via tn3270sPuNailTable. ")
_Tn3270sIpNailEntry_Object = MibTableRow
tn3270sIpNailEntry = _Tn3270sIpNailEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 54, 1, 7, 1, 1)
)
tn3270sIpNailEntry.setIndexNames(
    (0, "CISCO-TN3270SERVER-MIB", "tn3270sIndex"),
    (0, "CISCO-TN3270SERVER-MIB", "tn3270sIpNailClientIpAddr"),
    (0, "CISCO-TN3270SERVER-MIB", "tn3270sPuIndex"),
    (0, "CISCO-TN3270SERVER-MIB", "tn3270sIpNailLuFirst"),
)
if mibBuilder.loadTexts:
    tn3270sIpNailEntry.setStatus("current")
if mibBuilder.loadTexts:
    tn3270sIpNailEntry.setDescription("A list of entries to relate a PU to nailed clients. This table contains the same info as tn3270sPuNailTable. The indices are ordered to facilitate access to the info when the client IP address is known but not the PU index. This is necessitated due to the potentially large number of rows in the table. ")
_Tn3270sIpNailClientIpAddr_Type = IpAddress
_Tn3270sIpNailClientIpAddr_Object = MibTableColumn
tn3270sIpNailClientIpAddr = _Tn3270sIpNailClientIpAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 54, 1, 7, 1, 1, 1),
    _Tn3270sIpNailClientIpAddr_Type()
)
tn3270sIpNailClientIpAddr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    tn3270sIpNailClientIpAddr.setStatus("current")
if mibBuilder.loadTexts:
    tn3270sIpNailClientIpAddr.setDescription("The IP address of the nailed TN3270 client.")
_Tn3270sIpNailClientIpMask_Type = IpAddress
_Tn3270sIpNailClientIpMask_Object = MibTableColumn
tn3270sIpNailClientIpMask = _Tn3270sIpNailClientIpMask_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 54, 1, 7, 1, 1, 2),
    _Tn3270sIpNailClientIpMask_Type()
)
tn3270sIpNailClientIpMask.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    tn3270sIpNailClientIpMask.setStatus("current")
if mibBuilder.loadTexts:
    tn3270sIpNailClientIpMask.setDescription("The subnet mask of the nailed TN3270 client.")


class _Tn3270sIpNailType_Type(Integer32):
    """Custom type tn3270sIpNailType based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("screen", 1),
          ("printer", 2))
    )


_Tn3270sIpNailType_Type.__name__ = "Integer32"
_Tn3270sIpNailType_Object = MibTableColumn
tn3270sIpNailType = _Tn3270sIpNailType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 54, 1, 7, 1, 1, 3),
    _Tn3270sIpNailType_Type()
)
tn3270sIpNailType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    tn3270sIpNailType.setStatus("current")
if mibBuilder.loadTexts:
    tn3270sIpNailType.setDescription("The nailing type configured for the range of LUs within this PU is either screen or printer. screen - The range of LUs will only be connected to TN3270 clients with a device type which is not 328*. If an LU is statically configured at the host, then it should be configured with a screen DLOGMOD definition. printer - The range of LUs will only be connected to TN3270 clients with device type which is 328*. If an LU is statically configured at the host, then it should be configured with a printer DLOGMOD definition. ")


class _Tn3270sIpNailLuFirst_Type(Integer32):
    """Custom type tn3270sIpNailLuFirst based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 255),
    )


_Tn3270sIpNailLuFirst_Type.__name__ = "Integer32"
_Tn3270sIpNailLuFirst_Object = MibTableColumn
tn3270sIpNailLuFirst = _Tn3270sIpNailLuFirst_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 54, 1, 7, 1, 1, 4),
    _Tn3270sIpNailLuFirst_Type()
)
tn3270sIpNailLuFirst.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    tn3270sIpNailLuFirst.setStatus("current")
if mibBuilder.loadTexts:
    tn3270sIpNailLuFirst.setDescription("The first LU in this range nailed to this client ip address.")


class _Tn3270sIpNailLuLast_Type(Integer32):
    """Custom type tn3270sIpNailLuLast based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 255),
    )


_Tn3270sIpNailLuLast_Type.__name__ = "Integer32"
_Tn3270sIpNailLuLast_Object = MibTableColumn
tn3270sIpNailLuLast = _Tn3270sIpNailLuLast_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 54, 1, 7, 1, 1, 5),
    _Tn3270sIpNailLuLast_Type()
)
tn3270sIpNailLuLast.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    tn3270sIpNailLuLast.setStatus("current")
if mibBuilder.loadTexts:
    tn3270sIpNailLuLast.setDescription("The last LU in this range nailed to this client ip address.")
_CiscoTn3270ServerMIBNotificationPrefix_ObjectIdentity = ObjectIdentity
ciscoTn3270ServerMIBNotificationPrefix = _CiscoTn3270ServerMIBNotificationPrefix_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 54, 2)
)
_CiscoTn3270ServerMIBConformance_ObjectIdentity = ObjectIdentity
ciscoTn3270ServerMIBConformance = _CiscoTn3270ServerMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 54, 3)
)
_CiscoTn3270ServerMIBCompliances_ObjectIdentity = ObjectIdentity
ciscoTn3270ServerMIBCompliances = _CiscoTn3270ServerMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 54, 3, 1)
)
_CiscoTn3270ServerMIBGroups_ObjectIdentity = ObjectIdentity
ciscoTn3270ServerMIBGroups = _CiscoTn3270ServerMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 54, 3, 2)
)

# Managed Objects groups

ciscoTn3270ServerMIBGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 54, 3, 2, 1)
)
ciscoTn3270ServerMIBGroup.setObjects(
      *(("CISCO-TN3270SERVER-MIB", "tn3270sCpuCard"),
        ("CISCO-TN3270SERVER-MIB", "tn3270sMaxLus"),
        ("CISCO-TN3270SERVER-MIB", "tn3270sLusInUse"),
        ("CISCO-TN3270SERVER-MIB", "tn3270sStartupTime"),
        ("CISCO-TN3270SERVER-MIB", "tn3270sGlobalTcpPort"),
        ("CISCO-TN3270SERVER-MIB", "tn3270sGlobalIdleTimeout"),
        ("CISCO-TN3270SERVER-MIB", "tn3270sGlobalKeepAlive"),
        ("CISCO-TN3270SERVER-MIB", "tn3270sGlobalUnbindAction"),
        ("CISCO-TN3270SERVER-MIB", "tn3270sGlobalGenericPool"),
        ("CISCO-TN3270SERVER-MIB", "tn3270sTimingMarkSupported"),
        ("CISCO-TN3270SERVER-MIB", "tn3270sRunningTime"),
        ("CISCO-TN3270SERVER-MIB", "tn3270sStatsMaxSess"),
        ("CISCO-TN3270SERVER-MIB", "tn3270sStatsSpareSess"),
        ("CISCO-TN3270SERVER-MIB", "tn3270sStatsConnectsIn"),
        ("CISCO-TN3270SERVER-MIB", "tn3270sStatsDisconnects"),
        ("CISCO-TN3270SERVER-MIB", "tn3270sStatsTN3270ConnectsFailed"),
        ("CISCO-TN3270SERVER-MIB", "tn3270sStatsInboundChains"),
        ("CISCO-TN3270SERVER-MIB", "tn3270sStatsOutboundChains"),
        ("CISCO-TN3270SERVER-MIB", "tn3270sStatsSampledHostResponses"),
        ("CISCO-TN3270SERVER-MIB", "tn3270sStatsNetSampledHostResponseTime"),
        ("CISCO-TN3270SERVER-MIB", "tn3270sStatsSampledClientResponses"),
        ("CISCO-TN3270SERVER-MIB", "tn3270sStatsNetSampledClientResponseTime"),
        ("CISCO-TN3270SERVER-MIB", "tn3270sPuIpAddr"),
        ("CISCO-TN3270SERVER-MIB", "tn3270sPuTcpPort"),
        ("CISCO-TN3270SERVER-MIB", "tn3270sPuIdleTimeout"),
        ("CISCO-TN3270SERVER-MIB", "tn3270sPuKeepAlive"),
        ("CISCO-TN3270SERVER-MIB", "tn3270sPuUnbindAction"),
        ("CISCO-TN3270SERVER-MIB", "tn3270sPuGenericPool"),
        ("CISCO-TN3270SERVER-MIB", "tn3270sPuState"),
        ("CISCO-TN3270SERVER-MIB", "tn3270sPuType"),
        ("CISCO-TN3270SERVER-MIB", "tn3270sPuLuSeed"),
        ("CISCO-TN3270SERVER-MIB", "tn3270sLocalSapAddress"),
        ("CISCO-TN3270SERVER-MIB", "tn3270sRemoteSapAddress"),
        ("CISCO-TN3270SERVER-MIB", "tn3270sRemoteMacAddress"),
        ("CISCO-TN3270SERVER-MIB", "tn3270sIpPuIndex"),
        ("CISCO-TN3270SERVER-MIB", "tn3270sIpLuIndex"),
        ("CISCO-TN3270SERVER-MIB", "tn3270sLuClientAddr"),
        ("CISCO-TN3270SERVER-MIB", "tn3270sLuClientTcpPort"),
        ("CISCO-TN3270SERVER-MIB", "tn3270sLuTelnetType"),
        ("CISCO-TN3270SERVER-MIB", "tn3270sLuTermModel"),
        ("CISCO-TN3270SERVER-MIB", "tn3270sLuState"),
        ("CISCO-TN3270SERVER-MIB", "tn3270sLuCurInbPacing"),
        ("CISCO-TN3270SERVER-MIB", "tn3270sLuCurInbQsize"),
        ("CISCO-TN3270SERVER-MIB", "tn3270sLuCurOutQsize"),
        ("CISCO-TN3270SERVER-MIB", "tn3270sLuIdleTime"),
        ("CISCO-TN3270SERVER-MIB", "tn3270sLuType"),
        ("CISCO-TN3270SERVER-MIB", "tn3270sLuAppnLinkIndex"),
        ("CISCO-TN3270SERVER-MIB", "tn3270sLuLfsid"),
        ("CISCO-TN3270SERVER-MIB", "tn3270sLuEvents"))
)
if mibBuilder.loadTexts:
    ciscoTn3270ServerMIBGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoTn3270ServerMIBGroup.setDescription("A collection of objects providing Tn3270 ability to a Cisco agent.")

ciscoTn3270ServerMIBGroupObsolete = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 54, 3, 2, 2)
)
ciscoTn3270ServerMIBGroupObsolete.setObjects(
    ("CISCO-TN3270SERVER-MIB", "tn3270sLuLastEvent")
)
if mibBuilder.loadTexts:
    ciscoTn3270ServerMIBGroupObsolete.setStatus("obsolete")
if mibBuilder.loadTexts:
    ciscoTn3270ServerMIBGroupObsolete.setDescription("A collection of objects providing Tn3270 ability to a Cisco agent.")

ciscoTn3270ServerMIBGroupRev1 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 54, 3, 2, 3)
)
ciscoTn3270ServerMIBGroupRev1.setObjects(
      *(("CISCO-TN3270SERVER-MIB", "tn3270sPuIpPrecedenceScreen"),
        ("CISCO-TN3270SERVER-MIB", "tn3270sPuIpPrecedencePrinter"),
        ("CISCO-TN3270SERVER-MIB", "tn3270sPuIpTosScreen"),
        ("CISCO-TN3270SERVER-MIB", "tn3270sPuIpTosPrinter"),
        ("CISCO-TN3270SERVER-MIB", "tn3270sLuNail"),
        ("CISCO-TN3270SERVER-MIB", "tn3270sPuNailClientIpAddr"),
        ("CISCO-TN3270SERVER-MIB", "tn3270sPuNailClientIpMask"),
        ("CISCO-TN3270SERVER-MIB", "tn3270sPuNailType"),
        ("CISCO-TN3270SERVER-MIB", "tn3270sPuNailLuFirst"),
        ("CISCO-TN3270SERVER-MIB", "tn3270sPuNailLuLast"),
        ("CISCO-TN3270SERVER-MIB", "tn3270sIpNailClientIpAddr"),
        ("CISCO-TN3270SERVER-MIB", "tn3270sIpNailClientIpMask"),
        ("CISCO-TN3270SERVER-MIB", "tn3270sIpNailType"),
        ("CISCO-TN3270SERVER-MIB", "tn3270sIpNailLuFirst"),
        ("CISCO-TN3270SERVER-MIB", "tn3270sIpNailLuLast"))
)
if mibBuilder.loadTexts:
    ciscoTn3270ServerMIBGroupRev1.setStatus("current")
if mibBuilder.loadTexts:
    ciscoTn3270ServerMIBGroupRev1.setDescription("A collection of objects providing LU nailing and IP precedence features.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

ciscoTn3270ServerMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 54, 3, 1, 1)
)
ciscoTn3270ServerMIBCompliance.setObjects(
    ("CISCO-TN3270SERVER-MIB", "ciscoTn3270ServerMIBGroup")
)
if mibBuilder.loadTexts:
    ciscoTn3270ServerMIBCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoTn3270ServerMIBCompliance.setDescription("The compliance statement for entities which implement the Cisco Tn3270s MIB")

ciscoTn3270ServerMIBComplianceObsolete = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 54, 3, 1, 2)
)
ciscoTn3270ServerMIBComplianceObsolete.setObjects(
    ("CISCO-TN3270SERVER-MIB", "ciscoTn3270ServerMIBGroupObsolete")
)
if mibBuilder.loadTexts:
    ciscoTn3270ServerMIBComplianceObsolete.setStatus(
        "obsolete"
    )
if mibBuilder.loadTexts:
    ciscoTn3270ServerMIBComplianceObsolete.setDescription("The compliance statement for obsolete entities.")

ciscoTn3270ServerMIBComplianceRev1 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 54, 3, 1, 3)
)
ciscoTn3270ServerMIBComplianceRev1.setObjects(
      *(("CISCO-TN3270SERVER-MIB", "ciscoTn3270ServerMIBGroup"),
        ("CISCO-TN3270SERVER-MIB", "ciscoTn3270ServerMIBGroupRev1"))
)
if mibBuilder.loadTexts:
    ciscoTn3270ServerMIBComplianceRev1.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoTn3270ServerMIBComplianceRev1.setDescription("The compliance statement for the TN3270 Server.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-TN3270SERVER-MIB",
    **{"Tn3270sUnsigned32": Tn3270sUnsigned32,
       "Tn3270sTCPPort": Tn3270sTCPPort,
       "Tn3270sPUIndex": Tn3270sPUIndex,
       "Tn3270sLUIndex": Tn3270sLUIndex,
       "Tn3270sCpuCard": Tn3270sCpuCard,
       "ciscoTn3270ServerMIB": ciscoTn3270ServerMIB,
       "tn3270sObjects": tn3270sObjects,
       "tn3270sGlobal": tn3270sGlobal,
       "tn3270sGlobalTable": tn3270sGlobalTable,
       "tn3270sGlobalEntry": tn3270sGlobalEntry,
       "tn3270sIndex": tn3270sIndex,
       "tn3270sCpuCard": tn3270sCpuCard,
       "tn3270sMaxLus": tn3270sMaxLus,
       "tn3270sLusInUse": tn3270sLusInUse,
       "tn3270sStartupTime": tn3270sStartupTime,
       "tn3270sGlobalTcpPort": tn3270sGlobalTcpPort,
       "tn3270sGlobalIdleTimeout": tn3270sGlobalIdleTimeout,
       "tn3270sGlobalKeepAlive": tn3270sGlobalKeepAlive,
       "tn3270sGlobalUnbindAction": tn3270sGlobalUnbindAction,
       "tn3270sGlobalGenericPool": tn3270sGlobalGenericPool,
       "tn3270sTimingMarkSupported": tn3270sTimingMarkSupported,
       "tn3270sRunningTime": tn3270sRunningTime,
       "tn3270sStats": tn3270sStats,
       "tn3270sStatsTable": tn3270sStatsTable,
       "tn3270sStatsEntry": tn3270sStatsEntry,
       "tn3270sStatsServerAddr": tn3270sStatsServerAddr,
       "tn3270sStatsServerTcpPort": tn3270sStatsServerTcpPort,
       "tn3270sStatsMaxSess": tn3270sStatsMaxSess,
       "tn3270sStatsSpareSess": tn3270sStatsSpareSess,
       "tn3270sStatsConnectsIn": tn3270sStatsConnectsIn,
       "tn3270sStatsDisconnects": tn3270sStatsDisconnects,
       "tn3270sStatsTN3270ConnectsFailed": tn3270sStatsTN3270ConnectsFailed,
       "tn3270sStatsInboundChains": tn3270sStatsInboundChains,
       "tn3270sStatsOutboundChains": tn3270sStatsOutboundChains,
       "tn3270sStatsSampledHostResponses": tn3270sStatsSampledHostResponses,
       "tn3270sStatsNetSampledHostResponseTime": tn3270sStatsNetSampledHostResponseTime,
       "tn3270sStatsSampledClientResponses": tn3270sStatsSampledClientResponses,
       "tn3270sStatsNetSampledClientResponseTime": tn3270sStatsNetSampledClientResponseTime,
       "tn3270sPu": tn3270sPu,
       "tn3270sPuTable": tn3270sPuTable,
       "tn3270sPuEntry": tn3270sPuEntry,
       "tn3270sPuIndex": tn3270sPuIndex,
       "tn3270sPuIpAddr": tn3270sPuIpAddr,
       "tn3270sPuTcpPort": tn3270sPuTcpPort,
       "tn3270sPuIdleTimeout": tn3270sPuIdleTimeout,
       "tn3270sPuKeepAlive": tn3270sPuKeepAlive,
       "tn3270sPuUnbindAction": tn3270sPuUnbindAction,
       "tn3270sPuGenericPool": tn3270sPuGenericPool,
       "tn3270sPuState": tn3270sPuState,
       "tn3270sPuType": tn3270sPuType,
       "tn3270sPuLuSeed": tn3270sPuLuSeed,
       "tn3270sLocalSapAddress": tn3270sLocalSapAddress,
       "tn3270sRemoteSapAddress": tn3270sRemoteSapAddress,
       "tn3270sRemoteMacAddress": tn3270sRemoteMacAddress,
       "tn3270sPuIpPrecedenceScreen": tn3270sPuIpPrecedenceScreen,
       "tn3270sPuIpPrecedencePrinter": tn3270sPuIpPrecedencePrinter,
       "tn3270sPuIpTosScreen": tn3270sPuIpTosScreen,
       "tn3270sPuIpTosPrinter": tn3270sPuIpTosPrinter,
       "tn3270sIp": tn3270sIp,
       "tn3270sIpTable": tn3270sIpTable,
       "tn3270sIpEntry": tn3270sIpEntry,
       "tn3270sIpClientAddr": tn3270sIpClientAddr,
       "tn3270sIpClientTcpPort": tn3270sIpClientTcpPort,
       "tn3270sIpPuIndex": tn3270sIpPuIndex,
       "tn3270sIpLuIndex": tn3270sIpLuIndex,
       "tn3270sLu": tn3270sLu,
       "tn3270sLuTable": tn3270sLuTable,
       "tn3270sLuEntry": tn3270sLuEntry,
       "tn3270sLuPuIndex": tn3270sLuPuIndex,
       "tn3270sLuIndex": tn3270sLuIndex,
       "tn3270sLuClientAddr": tn3270sLuClientAddr,
       "tn3270sLuClientTcpPort": tn3270sLuClientTcpPort,
       "tn3270sLuTelnetType": tn3270sLuTelnetType,
       "tn3270sLuTermModel": tn3270sLuTermModel,
       "tn3270sLuState": tn3270sLuState,
       "tn3270sLuCurInbPacing": tn3270sLuCurInbPacing,
       "tn3270sLuCurInbQsize": tn3270sLuCurInbQsize,
       "tn3270sLuCurOutQsize": tn3270sLuCurOutQsize,
       "tn3270sLuIdleTime": tn3270sLuIdleTime,
       "tn3270sLuType": tn3270sLuType,
       "tn3270sLuAppnLinkIndex": tn3270sLuAppnLinkIndex,
       "tn3270sLuLfsid": tn3270sLuLfsid,
       "tn3270sLuLastEvent": tn3270sLuLastEvent,
       "tn3270sLuEvents": tn3270sLuEvents,
       "tn3270sLuNail": tn3270sLuNail,
       "tn3270sPuNail": tn3270sPuNail,
       "tn3270sPuNailTable": tn3270sPuNailTable,
       "tn3270sPuNailEntry": tn3270sPuNailEntry,
       "tn3270sPuNailClientIpAddr": tn3270sPuNailClientIpAddr,
       "tn3270sPuNailClientIpMask": tn3270sPuNailClientIpMask,
       "tn3270sPuNailType": tn3270sPuNailType,
       "tn3270sPuNailLuFirst": tn3270sPuNailLuFirst,
       "tn3270sPuNailLuLast": tn3270sPuNailLuLast,
       "tn3270sIpNail": tn3270sIpNail,
       "tn3270sIpNailTable": tn3270sIpNailTable,
       "tn3270sIpNailEntry": tn3270sIpNailEntry,
       "tn3270sIpNailClientIpAddr": tn3270sIpNailClientIpAddr,
       "tn3270sIpNailClientIpMask": tn3270sIpNailClientIpMask,
       "tn3270sIpNailType": tn3270sIpNailType,
       "tn3270sIpNailLuFirst": tn3270sIpNailLuFirst,
       "tn3270sIpNailLuLast": tn3270sIpNailLuLast,
       "ciscoTn3270ServerMIBNotificationPrefix": ciscoTn3270ServerMIBNotificationPrefix,
       "ciscoTn3270ServerMIBConformance": ciscoTn3270ServerMIBConformance,
       "ciscoTn3270ServerMIBCompliances": ciscoTn3270ServerMIBCompliances,
       "ciscoTn3270ServerMIBCompliance": ciscoTn3270ServerMIBCompliance,
       "ciscoTn3270ServerMIBComplianceObsolete": ciscoTn3270ServerMIBComplianceObsolete,
       "ciscoTn3270ServerMIBComplianceRev1": ciscoTn3270ServerMIBComplianceRev1,
       "ciscoTn3270ServerMIBGroups": ciscoTn3270ServerMIBGroups,
       "ciscoTn3270ServerMIBGroup": ciscoTn3270ServerMIBGroup,
       "ciscoTn3270ServerMIBGroupObsolete": ciscoTn3270ServerMIBGroupObsolete,
       "ciscoTn3270ServerMIBGroupRev1": ciscoTn3270ServerMIBGroupRev1}
)
