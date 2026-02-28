# SNMP MIB module (CISCO-IETF-BFD-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-IETF-BFD-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:31:58 2026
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

(ciscoExperiment,) = mibBuilder.importSymbols(
    "CISCO-SMI",
    "ciscoExperiment")

(InterfaceIndex,) = mibBuilder.importSymbols(
    "IF-MIB",
    "InterfaceIndex")

(InetAddress,
 InetAddressType,
 InetPortNumber) = mibBuilder.importSymbols(
    "INET-ADDRESS-MIB",
    "InetAddress",
    "InetAddressType",
    "InetPortNumber")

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
 StorageType,
 TextualConvention,
 TimeStamp,
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "RowStatus",
    "StorageType",
    "TextualConvention",
    "TimeStamp",
    "TruthValue")


# MODULE-IDENTITY

ciscoIetfBfdMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 137)
)
if mibBuilder.loadTexts:
    ciscoIetfBfdMIB.setRevisions(
        ("2011-03-14 00:00",
         "2010-02-18 00:00",
         "2008-04-24 00:00",
         "2007-06-04 00:00")
    )
if mibBuilder.loadTexts:
    ciscoIetfBfdMIB.setLastUpdated("201104160000Z")
if mibBuilder.loadTexts:
    ciscoIetfBfdMIB.setOrganization("IETF")
if mibBuilder.loadTexts:
    ciscoIetfBfdMIB.setContactInfo("Zafar Ali Cisco Systems, Inc. Email: zali@cisco.com A S Kiran Koushik Cisco Systems, Inc. Email: kkoushik@cisco.com Nobo Akiya Cisco Systems, G.K. Email: nobo@cisco.com")
if mibBuilder.loadTexts:
    ciscoIetfBfdMIB.setDescription("This document contains the Management information base for Bidirectional Forwarding Detection(BFD) Protocol as defined in draft-ietf-bfd-base-06.txt. BFD is a protocol intended to detect faults in the bidirectional path between two forwarding engines, including interfaces, data link(s), and to the extent possible the forwarding engines themselves, with potentially very low latency. It operates independently of media, data protocols, and routing protocols. This MIB module is based on the Internet Draft draft-ietf-bfd-mib-03.txt and draft-ietf-bfd-mib-04.txt")


# Types definitions


# TEXTUAL-CONVENTIONS



class CiscoBfdSessIndexTC(TextualConvention, Unsigned32):
    status = "current"
    displayHint = "d"
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )

    if mibBuilder.loadTexts:
        description = "An index used to uniquely identify BFD sessions."


class CiscoBfdInterval(TextualConvention, Unsigned32):
    status = "current"
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )

    if mibBuilder.loadTexts:
        description = "The BFD interval delay in microseconds."


class CiscoBfdDiag(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(0,
              1,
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
        *(("noDiagnostic", 0),
          ("controlDetectionTimeExpired", 1),
          ("echoFunctionFailed", 2),
          ("neighborSignaledSessionDown", 3),
          ("forwardingPlaneReset", 4),
          ("pathDown", 5),
          ("concatenatedPathDown", 6),
          ("administrativelyDown", 7),
          ("reverseConcatenatedPathDown", 8))
    )

    if mibBuilder.loadTexts:
        description = "A common BFD diagnostic code."


# MIB Managed Objects in the order of their OIDs

_CiscoBfdNotifications_ObjectIdentity = ObjectIdentity
ciscoBfdNotifications = _CiscoBfdNotifications_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 137, 0)
)
_CiscoBfdObjects_ObjectIdentity = ObjectIdentity
ciscoBfdObjects = _CiscoBfdObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 137, 1)
)
_CiscoBfdScalarObjects_ObjectIdentity = ObjectIdentity
ciscoBfdScalarObjects = _CiscoBfdScalarObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 137, 1, 1)
)


class _CiscoBfdAdminStatus_Type(Integer32):
    """Custom type ciscoBfdAdminStatus based on Integer32"""
    defaultValue = 1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("enabled", 1),
          ("disabled", 2))
    )


_CiscoBfdAdminStatus_Type.__name__ = "Integer32"
_CiscoBfdAdminStatus_Object = MibScalar
ciscoBfdAdminStatus = _CiscoBfdAdminStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 137, 1, 1, 1),
    _CiscoBfdAdminStatus_Type()
)
ciscoBfdAdminStatus.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ciscoBfdAdminStatus.setStatus("current")
if mibBuilder.loadTexts:
    ciscoBfdAdminStatus.setDescription("The global administrative status of BFD in this router. The value 'enabled' denotes that the BFD Process is active on at least one interface; 'disabled' disables it on all interfaces.")


class _CiscoBfdVersionNumber_Type(Unsigned32):
    """Custom type ciscoBfdVersionNumber based on Unsigned32"""
    defaultValue = 0


_CiscoBfdVersionNumber_Type.__name__ = "Unsigned32"
_CiscoBfdVersionNumber_Object = MibScalar
ciscoBfdVersionNumber = _CiscoBfdVersionNumber_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 137, 1, 1, 3),
    _CiscoBfdVersionNumber_Type()
)
ciscoBfdVersionNumber.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoBfdVersionNumber.setStatus("current")
if mibBuilder.loadTexts:
    ciscoBfdVersionNumber.setReference("BFD Version 0 (draft-katz-ward-bfd-02.txt)")
if mibBuilder.loadTexts:
    ciscoBfdVersionNumber.setDescription("The current version number of the BFD protocol.")


class _CiscoBfdSessNotificationsEnable_Type(TruthValue):
    """Custom type ciscoBfdSessNotificationsEnable based on TruthValue"""
    defaultValue = 2


_CiscoBfdSessNotificationsEnable_Type.__name__ = "TruthValue"
_CiscoBfdSessNotificationsEnable_Object = MibScalar
ciscoBfdSessNotificationsEnable = _CiscoBfdSessNotificationsEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 137, 1, 1, 4),
    _CiscoBfdSessNotificationsEnable_Type()
)
ciscoBfdSessNotificationsEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ciscoBfdSessNotificationsEnable.setStatus("current")
if mibBuilder.loadTexts:
    ciscoBfdSessNotificationsEnable.setReference("See also RFC3413 for explanation that notifications are under the ultimate control of the MIB modules in this document.")
if mibBuilder.loadTexts:
    ciscoBfdSessNotificationsEnable.setDescription("If this object is set to true(1), then it enables the emission of ciscoBfdSessUp and ciscoBfdSessDown notifications; otherwise these notifications are not emitted.")
_CiscoBfdSessTable_Object = MibTable
ciscoBfdSessTable = _CiscoBfdSessTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 137, 1, 2)
)
if mibBuilder.loadTexts:
    ciscoBfdSessTable.setStatus("current")
if mibBuilder.loadTexts:
    ciscoBfdSessTable.setReference("BFD Version 0 (draft-katz-ward-ciscoBfd-02.txt)")
if mibBuilder.loadTexts:
    ciscoBfdSessTable.setDescription("The BFD Session Table describes the BFD sessions.")
_CiscoBfdSessEntry_Object = MibTableRow
ciscoBfdSessEntry = _CiscoBfdSessEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 137, 1, 2, 1)
)
ciscoBfdSessEntry.setIndexNames(
    (0, "CISCO-IETF-BFD-MIB", "ciscoBfdSessIndex"),
)
if mibBuilder.loadTexts:
    ciscoBfdSessEntry.setStatus("current")
if mibBuilder.loadTexts:
    ciscoBfdSessEntry.setDescription("The BFD Session Entry describes BFD session.")
_CiscoBfdSessIndex_Type = CiscoBfdSessIndexTC
_CiscoBfdSessIndex_Object = MibTableColumn
ciscoBfdSessIndex = _CiscoBfdSessIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 137, 1, 2, 1, 1),
    _CiscoBfdSessIndex_Type()
)
ciscoBfdSessIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ciscoBfdSessIndex.setStatus("current")
if mibBuilder.loadTexts:
    ciscoBfdSessIndex.setDescription("This object contains an index used to represent a unique BFD session on this device.")
_CiscoBfdSessApplicationId_Type = Unsigned32
_CiscoBfdSessApplicationId_Object = MibTableColumn
ciscoBfdSessApplicationId = _CiscoBfdSessApplicationId_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 137, 1, 2, 1, 2),
    _CiscoBfdSessApplicationId_Type()
)
ciscoBfdSessApplicationId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoBfdSessApplicationId.setStatus("current")
if mibBuilder.loadTexts:
    ciscoBfdSessApplicationId.setDescription("This object contains an index used to indicate a local application which owns or maintains this BFD session. For instance, the MPLS VPN process may maintain a subset of the total number of BFD sessions. This application ID provides a convenient way to segregate sessions by the applications which maintain them.")


class _CiscoBfdSessDiscriminator_Type(Unsigned32):
    """Custom type ciscoBfdSessDiscriminator based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )


_CiscoBfdSessDiscriminator_Type.__name__ = "Unsigned32"
_CiscoBfdSessDiscriminator_Object = MibTableColumn
ciscoBfdSessDiscriminator = _CiscoBfdSessDiscriminator_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 137, 1, 2, 1, 3),
    _CiscoBfdSessDiscriminator_Type()
)
ciscoBfdSessDiscriminator.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoBfdSessDiscriminator.setStatus("current")
if mibBuilder.loadTexts:
    ciscoBfdSessDiscriminator.setDescription("This object specifies the local discriminator for this BFD session, used to uniquely identify it.")


class _CiscoBfdSessRemoteDiscr_Type(Unsigned32):
    """Custom type ciscoBfdSessRemoteDiscr based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_CiscoBfdSessRemoteDiscr_Type.__name__ = "Unsigned32"
_CiscoBfdSessRemoteDiscr_Object = MibTableColumn
ciscoBfdSessRemoteDiscr = _CiscoBfdSessRemoteDiscr_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 137, 1, 2, 1, 4),
    _CiscoBfdSessRemoteDiscr_Type()
)
ciscoBfdSessRemoteDiscr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoBfdSessRemoteDiscr.setStatus("current")
if mibBuilder.loadTexts:
    ciscoBfdSessRemoteDiscr.setDescription("This object specifies the session discriminator chosen by the remote system for this BFD session.")


class _CiscoBfdSessUdpPort_Type(InetPortNumber):
    """Custom type ciscoBfdSessUdpPort based on InetPortNumber"""
    defaultValue = 0


_CiscoBfdSessUdpPort_Type.__name__ = "InetPortNumber"
_CiscoBfdSessUdpPort_Object = MibTableColumn
ciscoBfdSessUdpPort = _CiscoBfdSessUdpPort_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 137, 1, 2, 1, 5),
    _CiscoBfdSessUdpPort_Type()
)
ciscoBfdSessUdpPort.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ciscoBfdSessUdpPort.setStatus("current")
if mibBuilder.loadTexts:
    ciscoBfdSessUdpPort.setReference("draft-katz-ward-bfd-02.txt and draft-raggarwa-mpls-bfd-00.txt")
if mibBuilder.loadTexts:
    ciscoBfdSessUdpPort.setDescription("The destination UDP Port for BFD. The default value is the well-known value for this port. BFD State failing(5) is only applicable if this BFD session is running version 0")


class _CiscoBfdSessState_Type(Integer32):
    """Custom type ciscoBfdSessState based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4,
              5)
        )
    )
    namedValues = NamedValues(
        *(("adminDown", 1),
          ("down", 2),
          ("init", 3),
          ("up", 4),
          ("failing", 5))
    )


_CiscoBfdSessState_Type.__name__ = "Integer32"
_CiscoBfdSessState_Object = MibTableColumn
ciscoBfdSessState = _CiscoBfdSessState_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 137, 1, 2, 1, 6),
    _CiscoBfdSessState_Type()
)
ciscoBfdSessState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoBfdSessState.setStatus("current")
if mibBuilder.loadTexts:
    ciscoBfdSessState.setDescription("The perceived state of the BFD session.")
_CiscoBfdSessRemoteHeardFlag_Type = TruthValue
_CiscoBfdSessRemoteHeardFlag_Object = MibTableColumn
ciscoBfdSessRemoteHeardFlag = _CiscoBfdSessRemoteHeardFlag_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 137, 1, 2, 1, 7),
    _CiscoBfdSessRemoteHeardFlag_Type()
)
ciscoBfdSessRemoteHeardFlag.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoBfdSessRemoteHeardFlag.setStatus("current")
if mibBuilder.loadTexts:
    ciscoBfdSessRemoteHeardFlag.setDescription("This object specifies status of BFD packet reception from the remote system. Specifically, it is set to true(1) if the local system is actively receiving BFD packets from the remote system, and is set to false(0) if the local system has not received BFD packets recently (within the detection time) or if the local system is attempting to tear down the BFD session.")
_CiscoBfdSessDiag_Type = CiscoBfdDiag
_CiscoBfdSessDiag_Object = MibTableColumn
ciscoBfdSessDiag = _CiscoBfdSessDiag_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 137, 1, 2, 1, 8),
    _CiscoBfdSessDiag_Type()
)
ciscoBfdSessDiag.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoBfdSessDiag.setStatus("current")
if mibBuilder.loadTexts:
    ciscoBfdSessDiag.setDescription("A diagnostic code specifying the local system's reason for the last transition of the session from up(1) to some other state.")


class _CiscoBfdSessOperMode_Type(Integer32):
    """Custom type ciscoBfdSessOperMode based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4)
        )
    )
    namedValues = NamedValues(
        *(("asyncModeWEchoFun", 1),
          ("asynchModeWOEchoFun", 2),
          ("demandModeWEchoFunction", 3),
          ("demandModeWOEchoFunction", 4))
    )


_CiscoBfdSessOperMode_Type.__name__ = "Integer32"
_CiscoBfdSessOperMode_Object = MibTableColumn
ciscoBfdSessOperMode = _CiscoBfdSessOperMode_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 137, 1, 2, 1, 9),
    _CiscoBfdSessOperMode_Type()
)
ciscoBfdSessOperMode.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoBfdSessOperMode.setStatus("current")
if mibBuilder.loadTexts:
    ciscoBfdSessOperMode.setDescription("This object specifies current operating mode that BFD session is operating in.")


class _CiscoBfdSessDemandModeDesiredFlag_Type(TruthValue):
    """Custom type ciscoBfdSessDemandModeDesiredFlag based on TruthValue"""
    defaultValue = 2


_CiscoBfdSessDemandModeDesiredFlag_Type.__name__ = "TruthValue"
_CiscoBfdSessDemandModeDesiredFlag_Object = MibTableColumn
ciscoBfdSessDemandModeDesiredFlag = _CiscoBfdSessDemandModeDesiredFlag_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 137, 1, 2, 1, 10),
    _CiscoBfdSessDemandModeDesiredFlag_Type()
)
ciscoBfdSessDemandModeDesiredFlag.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ciscoBfdSessDemandModeDesiredFlag.setStatus("current")
if mibBuilder.loadTexts:
    ciscoBfdSessDemandModeDesiredFlag.setDescription("This object indicates that the local system's desire to use Demand mode. Specifically, it is set to true(1) if the local system wishes to use Demand mode or false(0) if not")


class _CiscoBfdSessEchoFuncModeDesiredFlag_Type(TruthValue):
    """Custom type ciscoBfdSessEchoFuncModeDesiredFlag based on TruthValue"""
    defaultValue = 2


_CiscoBfdSessEchoFuncModeDesiredFlag_Type.__name__ = "TruthValue"
_CiscoBfdSessEchoFuncModeDesiredFlag_Object = MibTableColumn
ciscoBfdSessEchoFuncModeDesiredFlag = _CiscoBfdSessEchoFuncModeDesiredFlag_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 137, 1, 2, 1, 11),
    _CiscoBfdSessEchoFuncModeDesiredFlag_Type()
)
ciscoBfdSessEchoFuncModeDesiredFlag.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ciscoBfdSessEchoFuncModeDesiredFlag.setStatus("current")
if mibBuilder.loadTexts:
    ciscoBfdSessEchoFuncModeDesiredFlag.setDescription("This object indicates that the local system's desire to use Echo mode. Specifically, it is set to true(1) if the local system wishes to use Echo mode or false(0) if not")


class _CiscoBfdSessControlPlanIndepFlag_Type(TruthValue):
    """Custom type ciscoBfdSessControlPlanIndepFlag based on TruthValue"""
    defaultValue = 2


_CiscoBfdSessControlPlanIndepFlag_Type.__name__ = "TruthValue"
_CiscoBfdSessControlPlanIndepFlag_Object = MibTableColumn
ciscoBfdSessControlPlanIndepFlag = _CiscoBfdSessControlPlanIndepFlag_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 137, 1, 2, 1, 12),
    _CiscoBfdSessControlPlanIndepFlag_Type()
)
ciscoBfdSessControlPlanIndepFlag.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ciscoBfdSessControlPlanIndepFlag.setStatus("current")
if mibBuilder.loadTexts:
    ciscoBfdSessControlPlanIndepFlag.setDescription("This object indicates that the local system's ability to continue to function through a disruption of the control plane. Specifically, it is set to true(1) if the local system BFD implementation is independent of the control plane. Otherwise, the value is set to false(0)")
_CiscoBfdSessAddrType_Type = InetAddressType
_CiscoBfdSessAddrType_Object = MibTableColumn
ciscoBfdSessAddrType = _CiscoBfdSessAddrType_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 137, 1, 2, 1, 13),
    _CiscoBfdSessAddrType_Type()
)
ciscoBfdSessAddrType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ciscoBfdSessAddrType.setStatus("current")
if mibBuilder.loadTexts:
    ciscoBfdSessAddrType.setDescription("This object specifies IP address type of the neighboring IP address which is being monitored with this BFD session. Only values unknown(0), ipv4(1) or ipv6(2) have to be supported. A value of unknown(0) is allowed only when the outgoing interface is of type point-to-point, or when the BFD session is not associated with a specific interface. If any other unsupported values are attempted in a set operation, the agent MUST return an inconsistentValue error.")
_CiscoBfdSessAddr_Type = InetAddress
_CiscoBfdSessAddr_Object = MibTableColumn
ciscoBfdSessAddr = _CiscoBfdSessAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 137, 1, 2, 1, 14),
    _CiscoBfdSessAddr_Type()
)
ciscoBfdSessAddr.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ciscoBfdSessAddr.setStatus("current")
if mibBuilder.loadTexts:
    ciscoBfdSessAddr.setDescription("This object specifies the neighboring IP address which is being monitored with this BFD session. It can also be used to enabled BFD on a specific interface. The value is set to zero when BFD session is not associated with a specific interface.")
_CiscoBfdSessDesiredMinTxInterval_Type = CiscoBfdInterval
_CiscoBfdSessDesiredMinTxInterval_Object = MibTableColumn
ciscoBfdSessDesiredMinTxInterval = _CiscoBfdSessDesiredMinTxInterval_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 137, 1, 2, 1, 15),
    _CiscoBfdSessDesiredMinTxInterval_Type()
)
ciscoBfdSessDesiredMinTxInterval.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ciscoBfdSessDesiredMinTxInterval.setStatus("current")
if mibBuilder.loadTexts:
    ciscoBfdSessDesiredMinTxInterval.setDescription("This object specifies the minimum interval, in microseconds, that the local system would like to use when transmitting BFD Control packets.")
_CiscoBfdSessReqMinRxInterval_Type = CiscoBfdInterval
_CiscoBfdSessReqMinRxInterval_Object = MibTableColumn
ciscoBfdSessReqMinRxInterval = _CiscoBfdSessReqMinRxInterval_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 137, 1, 2, 1, 16),
    _CiscoBfdSessReqMinRxInterval_Type()
)
ciscoBfdSessReqMinRxInterval.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ciscoBfdSessReqMinRxInterval.setStatus("current")
if mibBuilder.loadTexts:
    ciscoBfdSessReqMinRxInterval.setDescription("This object specifies the minimum interval, in microseconds, between received BFD Control packets the local system is capable of supporting.")
_CiscoBfdSessReqMinEchoRxInterval_Type = CiscoBfdInterval
_CiscoBfdSessReqMinEchoRxInterval_Object = MibTableColumn
ciscoBfdSessReqMinEchoRxInterval = _CiscoBfdSessReqMinEchoRxInterval_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 137, 1, 2, 1, 17),
    _CiscoBfdSessReqMinEchoRxInterval_Type()
)
ciscoBfdSessReqMinEchoRxInterval.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ciscoBfdSessReqMinEchoRxInterval.setStatus("current")
if mibBuilder.loadTexts:
    ciscoBfdSessReqMinEchoRxInterval.setDescription("This object specifies the minimum interval, in microseconds, between received BFD Echo packets that this system is capable of supporting.")
_CiscoBfdSessDetectMult_Type = Unsigned32
_CiscoBfdSessDetectMult_Object = MibTableColumn
ciscoBfdSessDetectMult = _CiscoBfdSessDetectMult_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 137, 1, 2, 1, 18),
    _CiscoBfdSessDetectMult_Type()
)
ciscoBfdSessDetectMult.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ciscoBfdSessDetectMult.setStatus("current")
if mibBuilder.loadTexts:
    ciscoBfdSessDetectMult.setDescription("This object specifies the Detect time multiplier.")
_CiscoBfdSessStorType_Type = StorageType
_CiscoBfdSessStorType_Object = MibTableColumn
ciscoBfdSessStorType = _CiscoBfdSessStorType_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 137, 1, 2, 1, 19),
    _CiscoBfdSessStorType_Type()
)
ciscoBfdSessStorType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ciscoBfdSessStorType.setStatus("current")
if mibBuilder.loadTexts:
    ciscoBfdSessStorType.setDescription("This variable indicates the storage type for this object. Conceptual rows having the value 'permanent' need not allow write-access to any columnar objects in the row.")
_CiscoBfdSessRowStatus_Type = RowStatus
_CiscoBfdSessRowStatus_Object = MibTableColumn
ciscoBfdSessRowStatus = _CiscoBfdSessRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 137, 1, 2, 1, 20),
    _CiscoBfdSessRowStatus_Type()
)
ciscoBfdSessRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ciscoBfdSessRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    ciscoBfdSessRowStatus.setDescription("This variable is used to create, modify, and/or delete a row in this table. When a row in this table has a row in the active(1) state, no objects in this row can be modified except the ciscoBfdSessRowStatus and ciscoBfdSessStorageType.")


class _CiscoBfdSessAuthPresFlag_Type(TruthValue):
    """Custom type ciscoBfdSessAuthPresFlag based on TruthValue"""
    defaultValue = 2


_CiscoBfdSessAuthPresFlag_Type.__name__ = "TruthValue"
_CiscoBfdSessAuthPresFlag_Object = MibTableColumn
ciscoBfdSessAuthPresFlag = _CiscoBfdSessAuthPresFlag_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 137, 1, 2, 1, 21),
    _CiscoBfdSessAuthPresFlag_Type()
)
ciscoBfdSessAuthPresFlag.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ciscoBfdSessAuthPresFlag.setStatus("current")
if mibBuilder.loadTexts:
    ciscoBfdSessAuthPresFlag.setDescription("This object indicates that the local system's desire to use Authentication. Specifically, it is set to true(1) if the local system wishes the session to be authenticated or false(0) if not")


class _CiscoBfdSessAuthenticationType_Type(Integer32):
    """Custom type ciscoBfdSessAuthenticationType based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4,
              5)
        )
    )
    namedValues = NamedValues(
        *(("simplePassword", 1),
          ("keyedMD5", 2),
          ("meticulousKeyedMD5", 3),
          ("keyedSHA1", 4),
          ("meticulousKeyedSHA1", 5))
    )


_CiscoBfdSessAuthenticationType_Type.__name__ = "Integer32"
_CiscoBfdSessAuthenticationType_Object = MibTableColumn
ciscoBfdSessAuthenticationType = _CiscoBfdSessAuthenticationType_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 137, 1, 2, 1, 22),
    _CiscoBfdSessAuthenticationType_Type()
)
ciscoBfdSessAuthenticationType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ciscoBfdSessAuthenticationType.setStatus("current")
if mibBuilder.loadTexts:
    ciscoBfdSessAuthenticationType.setDescription("The Authentication Type used for this BFD session. This field is valid only when the Authentication Present bit is set")


class _CiscoBfdSessVersionNumber_Type(Unsigned32):
    """Custom type ciscoBfdSessVersionNumber based on Unsigned32"""
    defaultValue = 0


_CiscoBfdSessVersionNumber_Type.__name__ = "Unsigned32"
_CiscoBfdSessVersionNumber_Object = MibTableColumn
ciscoBfdSessVersionNumber = _CiscoBfdSessVersionNumber_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 137, 1, 2, 1, 23),
    _CiscoBfdSessVersionNumber_Type()
)
ciscoBfdSessVersionNumber.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoBfdSessVersionNumber.setStatus("current")
if mibBuilder.loadTexts:
    ciscoBfdSessVersionNumber.setReference("BFD Version 0 (draft-katz-ward-bfd-02.txt) and BFD Version 1 (draft-ietf-bfd-base-07.txt)")
if mibBuilder.loadTexts:
    ciscoBfdSessVersionNumber.setDescription("The version number of the BFD protocol that this session is running in.")


class _CiscoBfdSessType_Type(Integer32):
    """Custom type ciscoBfdSessType based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("singleHop", 1),
          ("multiHop", 2))
    )


_CiscoBfdSessType_Type.__name__ = "Integer32"
_CiscoBfdSessType_Object = MibTableColumn
ciscoBfdSessType = _CiscoBfdSessType_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 137, 1, 2, 1, 24),
    _CiscoBfdSessType_Type()
)
ciscoBfdSessType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoBfdSessType.setStatus("current")
if mibBuilder.loadTexts:
    ciscoBfdSessType.setDescription("The type of this BFD session.")
_CiscoBfdSessInterface_Type = InterfaceIndex
_CiscoBfdSessInterface_Object = MibTableColumn
ciscoBfdSessInterface = _CiscoBfdSessInterface_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 137, 1, 2, 1, 25),
    _CiscoBfdSessInterface_Type()
)
ciscoBfdSessInterface.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoBfdSessInterface.setStatus("current")
if mibBuilder.loadTexts:
    ciscoBfdSessInterface.setDescription("This object contains an interface index used to indicate the interface which this BFD session is running on.")
_CiscoBfdSessPerfTable_Object = MibTable
ciscoBfdSessPerfTable = _CiscoBfdSessPerfTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 137, 1, 3)
)
if mibBuilder.loadTexts:
    ciscoBfdSessPerfTable.setStatus("current")
if mibBuilder.loadTexts:
    ciscoBfdSessPerfTable.setDescription("This table specifies BFD Session performance counters.")
_CiscoBfdSessPerfEntry_Object = MibTableRow
ciscoBfdSessPerfEntry = _CiscoBfdSessPerfEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 137, 1, 3, 1)
)
if mibBuilder.loadTexts:
    ciscoBfdSessPerfEntry.setStatus("current")
if mibBuilder.loadTexts:
    ciscoBfdSessPerfEntry.setDescription("An entry in this table is created by a BFD-enabled node for every BFD Session. ciscoBfdCounterDiscontinuityTime is used to indicate potential discontinuity for all counter objects in this table.")
_CiscoBfdSessPerfPktIn_Type = Counter32
_CiscoBfdSessPerfPktIn_Object = MibTableColumn
ciscoBfdSessPerfPktIn = _CiscoBfdSessPerfPktIn_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 137, 1, 3, 1, 1),
    _CiscoBfdSessPerfPktIn_Type()
)
ciscoBfdSessPerfPktIn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoBfdSessPerfPktIn.setStatus("current")
if mibBuilder.loadTexts:
    ciscoBfdSessPerfPktIn.setDescription("The total number of BFD messages received for this BFD session.")
_CiscoBfdSessPerfPktOut_Type = Counter32
_CiscoBfdSessPerfPktOut_Object = MibTableColumn
ciscoBfdSessPerfPktOut = _CiscoBfdSessPerfPktOut_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 137, 1, 3, 1, 2),
    _CiscoBfdSessPerfPktOut_Type()
)
ciscoBfdSessPerfPktOut.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoBfdSessPerfPktOut.setStatus("current")
if mibBuilder.loadTexts:
    ciscoBfdSessPerfPktOut.setDescription("The total number of BFD messages sent for this BFD session.")
_CiscoBfdSessUpTime_Type = TimeStamp
_CiscoBfdSessUpTime_Object = MibTableColumn
ciscoBfdSessUpTime = _CiscoBfdSessUpTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 137, 1, 3, 1, 3),
    _CiscoBfdSessUpTime_Type()
)
ciscoBfdSessUpTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoBfdSessUpTime.setStatus("current")
if mibBuilder.loadTexts:
    ciscoBfdSessUpTime.setDescription("The value of sysUpTime on the most recent occasion at which the session came up. If no such up event exists this object contains a zero value.")
_CiscoBfdSessPerfLastSessDownTime_Type = TimeStamp
_CiscoBfdSessPerfLastSessDownTime_Object = MibTableColumn
ciscoBfdSessPerfLastSessDownTime = _CiscoBfdSessPerfLastSessDownTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 137, 1, 3, 1, 4),
    _CiscoBfdSessPerfLastSessDownTime_Type()
)
ciscoBfdSessPerfLastSessDownTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoBfdSessPerfLastSessDownTime.setStatus("current")
if mibBuilder.loadTexts:
    ciscoBfdSessPerfLastSessDownTime.setDescription("The value of sysUpTime on the most recent occasion at which the last time communication was lost with the neighbor. If no such down event exist this object contains a zero value.")
_CiscoBfdSessPerfLastCommLostDiag_Type = CiscoBfdDiag
_CiscoBfdSessPerfLastCommLostDiag_Object = MibTableColumn
ciscoBfdSessPerfLastCommLostDiag = _CiscoBfdSessPerfLastCommLostDiag_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 137, 1, 3, 1, 5),
    _CiscoBfdSessPerfLastCommLostDiag_Type()
)
ciscoBfdSessPerfLastCommLostDiag.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoBfdSessPerfLastCommLostDiag.setStatus("current")
if mibBuilder.loadTexts:
    ciscoBfdSessPerfLastCommLostDiag.setDescription("The BFD diag code for the last time communication was lost with the neighbor. If no such down event exists this object contains a zero value.")
_CiscoBfdSessPerfSessUpCount_Type = Counter32
_CiscoBfdSessPerfSessUpCount_Object = MibTableColumn
ciscoBfdSessPerfSessUpCount = _CiscoBfdSessPerfSessUpCount_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 137, 1, 3, 1, 6),
    _CiscoBfdSessPerfSessUpCount_Type()
)
ciscoBfdSessPerfSessUpCount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoBfdSessPerfSessUpCount.setStatus("current")
if mibBuilder.loadTexts:
    ciscoBfdSessPerfSessUpCount.setDescription("The number of times this session has gone into the Up state since the router last rebooted.")
_CiscoBfdSessPerfDiscTime_Type = TimeStamp
_CiscoBfdSessPerfDiscTime_Object = MibTableColumn
ciscoBfdSessPerfDiscTime = _CiscoBfdSessPerfDiscTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 137, 1, 3, 1, 7),
    _CiscoBfdSessPerfDiscTime_Type()
)
ciscoBfdSessPerfDiscTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoBfdSessPerfDiscTime.setStatus("current")
if mibBuilder.loadTexts:
    ciscoBfdSessPerfDiscTime.setDescription("The value of sysUpTime on the most recent occasion at which any one or more of the session counters suffered a discontinuity. The relevant counters are the specific instances associated with this BFD session of any Counter32 object contained in the ciscoBfdSessPerfTable. If no such discontinuities have occurred since the last re-initialization of the local management subsystem, then this object contains a zero value.")
_CiscoBfdSessPerfPktInHC_Type = Counter64
_CiscoBfdSessPerfPktInHC_Object = MibTableColumn
ciscoBfdSessPerfPktInHC = _CiscoBfdSessPerfPktInHC_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 137, 1, 3, 1, 8),
    _CiscoBfdSessPerfPktInHC_Type()
)
ciscoBfdSessPerfPktInHC.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoBfdSessPerfPktInHC.setStatus("current")
if mibBuilder.loadTexts:
    ciscoBfdSessPerfPktInHC.setDescription("This value represents the total number of BFD messages received for this BFD session. It MUST be equal to the least significant 32 bits of ciscoBfdSessPerfPktIn if ciscoBfdSessPerfPktInHC is supported according to the rules spelled out in RFC2863.")
_CiscoBfdSessPerfPktOutHC_Type = Counter64
_CiscoBfdSessPerfPktOutHC_Object = MibTableColumn
ciscoBfdSessPerfPktOutHC = _CiscoBfdSessPerfPktOutHC_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 137, 1, 3, 1, 9),
    _CiscoBfdSessPerfPktOutHC_Type()
)
ciscoBfdSessPerfPktOutHC.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoBfdSessPerfPktOutHC.setStatus("current")
if mibBuilder.loadTexts:
    ciscoBfdSessPerfPktOutHC.setDescription("This value represents the total number of total number of BFD messages transmitted for this BFD session. It MUST be equal to the least significant 32 bits of ciscoBfdSessPerfPktIn if ciscoBfdSessPerfPktOutHC is supported according to the rules spelled out in RFC2863.")
_CiscoBfdSessMapTable_Object = MibTable
ciscoBfdSessMapTable = _CiscoBfdSessMapTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 137, 1, 4)
)
if mibBuilder.loadTexts:
    ciscoBfdSessMapTable.setStatus("current")
if mibBuilder.loadTexts:
    ciscoBfdSessMapTable.setReference("BFD Version 0 (draft-katz-ward-bfd-02.txt)")
if mibBuilder.loadTexts:
    ciscoBfdSessMapTable.setDescription("The BFD Session Mapping Table maps the complex indexing of the BFD sessions to the flat CiscoBfdSessIndexTC used in the ciscoBfdSessTable.")
_CiscoBfdSessMapEntry_Object = MibTableRow
ciscoBfdSessMapEntry = _CiscoBfdSessMapEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 137, 1, 4, 1)
)
ciscoBfdSessMapEntry.setIndexNames(
    (0, "CISCO-IETF-BFD-MIB", "ciscoBfdSessApplicationId"),
    (0, "CISCO-IETF-BFD-MIB", "ciscoBfdSessDiscriminator"),
    (0, "CISCO-IETF-BFD-MIB", "ciscoBfdSessAddrType"),
    (0, "CISCO-IETF-BFD-MIB", "ciscoBfdSessAddr"),
)
if mibBuilder.loadTexts:
    ciscoBfdSessMapEntry.setStatus("current")
if mibBuilder.loadTexts:
    ciscoBfdSessMapEntry.setDescription("The BFD Session Entry describes BFD session that is mapped to this index.")
_CiscoBfdSessMapBfdIndex_Type = CiscoBfdSessIndexTC
_CiscoBfdSessMapBfdIndex_Object = MibTableColumn
ciscoBfdSessMapBfdIndex = _CiscoBfdSessMapBfdIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 137, 1, 4, 1, 1),
    _CiscoBfdSessMapBfdIndex_Type()
)
ciscoBfdSessMapBfdIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoBfdSessMapBfdIndex.setStatus("current")
if mibBuilder.loadTexts:
    ciscoBfdSessMapBfdIndex.setDescription("This object indicates the CiscoBfdSessIndexTC referred to by the indices of this row. In essence, a mapping is provided between these indices and the ciscoBfdSessTable.")
_CiscoBfdSessDiscMapTable_Object = MibTable
ciscoBfdSessDiscMapTable = _CiscoBfdSessDiscMapTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 137, 1, 5)
)
if mibBuilder.loadTexts:
    ciscoBfdSessDiscMapTable.setStatus("current")
if mibBuilder.loadTexts:
    ciscoBfdSessDiscMapTable.setReference("BFD Version 0 (draft-katz-ward-bfd-02.txt)")
if mibBuilder.loadTexts:
    ciscoBfdSessDiscMapTable.setDescription("The BFD Session Discriminator Mapping Table maps a local discriminator value to associated BFD sessions' CiscoBfdSessIndexTC used in the ciscoBfdSessTable.")
_CiscoBfdSessDiscMapEntry_Object = MibTableRow
ciscoBfdSessDiscMapEntry = _CiscoBfdSessDiscMapEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 137, 1, 5, 1)
)
ciscoBfdSessDiscMapEntry.setIndexNames(
    (0, "CISCO-IETF-BFD-MIB", "ciscoBfdSessDiscriminator"),
)
if mibBuilder.loadTexts:
    ciscoBfdSessDiscMapEntry.setStatus("current")
if mibBuilder.loadTexts:
    ciscoBfdSessDiscMapEntry.setDescription("Each row contains a mapping between a local discriminator value to an entry in ciscoBfdSessTable.")
_CiscoBfdSessDiscMapIndex_Type = CiscoBfdSessIndexTC
_CiscoBfdSessDiscMapIndex_Object = MibTableColumn
ciscoBfdSessDiscMapIndex = _CiscoBfdSessDiscMapIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 137, 1, 5, 1, 1),
    _CiscoBfdSessDiscMapIndex_Type()
)
ciscoBfdSessDiscMapIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoBfdSessDiscMapIndex.setStatus("current")
if mibBuilder.loadTexts:
    ciscoBfdSessDiscMapIndex.setDescription("This object indicates the CiscoBfdSessIndexTC referred to by the index of this row. In essence, a mapping is provided between this index and the ciscoBfdSessTable.")
_CiscoBfdSessIpMapTable_Object = MibTable
ciscoBfdSessIpMapTable = _CiscoBfdSessIpMapTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 137, 1, 6)
)
if mibBuilder.loadTexts:
    ciscoBfdSessIpMapTable.setStatus("current")
if mibBuilder.loadTexts:
    ciscoBfdSessIpMapTable.setReference("BFD Version 0 (draft-katz-ward-bfd-02.txt)")
if mibBuilder.loadTexts:
    ciscoBfdSessIpMapTable.setDescription("The BFD Session IP Mapping Table maps given ciscoBfdSessInterface, ciscoBfdSessAddrType, and ciscoBbfdSessAddr to an associated BFD sessions' CiscoBfdSessIndexTC used in the ciscoBfdSessTable. This table SHOULD contains those BFD sessions are of IP type: singleHop(1) and multiHop(2).")
_CiscoBfdSessIpMapEntry_Object = MibTableRow
ciscoBfdSessIpMapEntry = _CiscoBfdSessIpMapEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 137, 1, 6, 1)
)
ciscoBfdSessIpMapEntry.setIndexNames(
    (0, "CISCO-IETF-BFD-MIB", "ciscoBfdSessInterface"),
    (0, "CISCO-IETF-BFD-MIB", "ciscoBfdSessAddrType"),
    (0, "CISCO-IETF-BFD-MIB", "ciscoBfdSessAddr"),
)
if mibBuilder.loadTexts:
    ciscoBfdSessIpMapEntry.setStatus("current")
if mibBuilder.loadTexts:
    ciscoBfdSessIpMapEntry.setDescription("Each row contains a mapping between ciscoBfdSessInterface, ciscoBfdSessAddrType and ciscoBfdSessAddr values to an entry in ciscoBfdSessTable.")
_CiscoBfdSessIpMapIndex_Type = CiscoBfdSessIndexTC
_CiscoBfdSessIpMapIndex_Object = MibTableColumn
ciscoBfdSessIpMapIndex = _CiscoBfdSessIpMapIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 137, 1, 6, 1, 1),
    _CiscoBfdSessIpMapIndex_Type()
)
ciscoBfdSessIpMapIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoBfdSessIpMapIndex.setStatus("current")
if mibBuilder.loadTexts:
    ciscoBfdSessIpMapIndex.setDescription("This object indicates the CiscoBfdSessIndexTC referred to by the indices of this row. In essence, a mapping is provided between these indices and an entry in ciscoBfdSessTable.")
_CiscoBfdConformance_ObjectIdentity = ObjectIdentity
ciscoBfdConformance = _CiscoBfdConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 137, 3)
)
_CiscoBfdGroups_ObjectIdentity = ObjectIdentity
ciscoBfdGroups = _CiscoBfdGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 137, 3, 1)
)
_CiscoBfdCompliances_ObjectIdentity = ObjectIdentity
ciscoBfdCompliances = _CiscoBfdCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 137, 3, 2)
)
ciscoBfdSessEntry.registerAugmentions(
    ("CISCO-IETF-BFD-MIB",
     "ciscoBfdSessPerfEntry")
)
ciscoBfdSessPerfEntry.setIndexNames(*ciscoBfdSessEntry.getIndexNames())

# Managed Objects groups

ciscoBfdSessionGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 137, 3, 1, 1)
)
ciscoBfdSessionGroup.setObjects(
      *(("CISCO-IETF-BFD-MIB", "ciscoBfdSessNotificationsEnable"),
        ("CISCO-IETF-BFD-MIB", "ciscoBfdAdminStatus"),
        ("CISCO-IETF-BFD-MIB", "ciscoBfdVersionNumber"),
        ("CISCO-IETF-BFD-MIB", "ciscoBfdSessApplicationId"),
        ("CISCO-IETF-BFD-MIB", "ciscoBfdSessDiscriminator"),
        ("CISCO-IETF-BFD-MIB", "ciscoBfdSessAddrType"),
        ("CISCO-IETF-BFD-MIB", "ciscoBfdSessAddr"),
        ("CISCO-IETF-BFD-MIB", "ciscoBfdSessRemoteDiscr"),
        ("CISCO-IETF-BFD-MIB", "ciscoBfdSessUdpPort"),
        ("CISCO-IETF-BFD-MIB", "ciscoBfdSessState"),
        ("CISCO-IETF-BFD-MIB", "ciscoBfdSessRemoteHeardFlag"),
        ("CISCO-IETF-BFD-MIB", "ciscoBfdSessDiag"),
        ("CISCO-IETF-BFD-MIB", "ciscoBfdSessOperMode"),
        ("CISCO-IETF-BFD-MIB", "ciscoBfdSessDemandModeDesiredFlag"),
        ("CISCO-IETF-BFD-MIB", "ciscoBfdSessEchoFuncModeDesiredFlag"),
        ("CISCO-IETF-BFD-MIB", "ciscoBfdSessControlPlanIndepFlag"),
        ("CISCO-IETF-BFD-MIB", "ciscoBfdSessDesiredMinTxInterval"),
        ("CISCO-IETF-BFD-MIB", "ciscoBfdSessReqMinRxInterval"),
        ("CISCO-IETF-BFD-MIB", "ciscoBfdSessReqMinEchoRxInterval"),
        ("CISCO-IETF-BFD-MIB", "ciscoBfdSessDetectMult"),
        ("CISCO-IETF-BFD-MIB", "ciscoBfdSessStorType"),
        ("CISCO-IETF-BFD-MIB", "ciscoBfdSessRowStatus"),
        ("CISCO-IETF-BFD-MIB", "ciscoBfdSessMapBfdIndex"),
        ("CISCO-IETF-BFD-MIB", "ciscoBfdSessAuthPresFlag"),
        ("CISCO-IETF-BFD-MIB", "ciscoBfdSessAuthenticationType"))
)
if mibBuilder.loadTexts:
    ciscoBfdSessionGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    ciscoBfdSessionGroup.setDescription("Collection of objects needed for BFD sessions.")

ciscoBfdSessionPerfGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 137, 3, 1, 2)
)
ciscoBfdSessionPerfGroup.setObjects(
      *(("CISCO-IETF-BFD-MIB", "ciscoBfdSessPerfPktIn"),
        ("CISCO-IETF-BFD-MIB", "ciscoBfdSessPerfPktOut"),
        ("CISCO-IETF-BFD-MIB", "ciscoBfdSessUpTime"),
        ("CISCO-IETF-BFD-MIB", "ciscoBfdSessPerfLastSessDownTime"),
        ("CISCO-IETF-BFD-MIB", "ciscoBfdSessPerfLastCommLostDiag"),
        ("CISCO-IETF-BFD-MIB", "ciscoBfdSessPerfSessUpCount"),
        ("CISCO-IETF-BFD-MIB", "ciscoBfdSessPerfDiscTime"))
)
if mibBuilder.loadTexts:
    ciscoBfdSessionPerfGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoBfdSessionPerfGroup.setDescription("Collection of objects needed to monitor the performance of BFD sessions.")

ciscoBfdSessionPerfHCGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 137, 3, 1, 3)
)
ciscoBfdSessionPerfHCGroup.setObjects(
      *(("CISCO-IETF-BFD-MIB", "ciscoBfdSessPerfPktInHC"),
        ("CISCO-IETF-BFD-MIB", "ciscoBfdSessPerfPktOutHC"))
)
if mibBuilder.loadTexts:
    ciscoBfdSessionPerfHCGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoBfdSessionPerfHCGroup.setDescription("Collection of objects needed to monitor the performance of BFD sessions for which the values of ciscoBfdSessPerfPktIn, ciscoBfdSessPerfPktOut wrap around too quickly.")

ciscoBfdSession0304Group = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 137, 3, 1, 5)
)
ciscoBfdSession0304Group.setObjects(
      *(("CISCO-IETF-BFD-MIB", "ciscoBfdSessNotificationsEnable"),
        ("CISCO-IETF-BFD-MIB", "ciscoBfdAdminStatus"),
        ("CISCO-IETF-BFD-MIB", "ciscoBfdSessDiscriminator"),
        ("CISCO-IETF-BFD-MIB", "ciscoBfdSessAddrType"),
        ("CISCO-IETF-BFD-MIB", "ciscoBfdSessAddr"),
        ("CISCO-IETF-BFD-MIB", "ciscoBfdSessRemoteDiscr"),
        ("CISCO-IETF-BFD-MIB", "ciscoBfdSessUdpPort"),
        ("CISCO-IETF-BFD-MIB", "ciscoBfdSessState"),
        ("CISCO-IETF-BFD-MIB", "ciscoBfdSessRemoteHeardFlag"),
        ("CISCO-IETF-BFD-MIB", "ciscoBfdSessDiag"),
        ("CISCO-IETF-BFD-MIB", "ciscoBfdSessOperMode"),
        ("CISCO-IETF-BFD-MIB", "ciscoBfdSessDemandModeDesiredFlag"),
        ("CISCO-IETF-BFD-MIB", "ciscoBfdSessEchoFuncModeDesiredFlag"),
        ("CISCO-IETF-BFD-MIB", "ciscoBfdSessControlPlanIndepFlag"),
        ("CISCO-IETF-BFD-MIB", "ciscoBfdSessDesiredMinTxInterval"),
        ("CISCO-IETF-BFD-MIB", "ciscoBfdSessReqMinRxInterval"),
        ("CISCO-IETF-BFD-MIB", "ciscoBfdSessReqMinEchoRxInterval"),
        ("CISCO-IETF-BFD-MIB", "ciscoBfdSessDetectMult"),
        ("CISCO-IETF-BFD-MIB", "ciscoBfdSessStorType"),
        ("CISCO-IETF-BFD-MIB", "ciscoBfdSessRowStatus"),
        ("CISCO-IETF-BFD-MIB", "ciscoBfdSessAuthPresFlag"),
        ("CISCO-IETF-BFD-MIB", "ciscoBfdSessAuthenticationType"))
)
if mibBuilder.loadTexts:
    ciscoBfdSession0304Group.setStatus("current")
if mibBuilder.loadTexts:
    ciscoBfdSession0304Group.setDescription("Collection of objects needed for BFD sessions for both draft-ietf-bfd-mib-03.txt and draft-ietf-bfd-mib-04.txt.")

ciscoBfdSession03Group = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 137, 3, 1, 6)
)
ciscoBfdSession03Group.setObjects(
      *(("CISCO-IETF-BFD-MIB", "ciscoBfdVersionNumber"),
        ("CISCO-IETF-BFD-MIB", "ciscoBfdSessApplicationId"),
        ("CISCO-IETF-BFD-MIB", "ciscoBfdSessMapBfdIndex"))
)
if mibBuilder.loadTexts:
    ciscoBfdSession03Group.setStatus("current")
if mibBuilder.loadTexts:
    ciscoBfdSession03Group.setDescription("Collection of objects needed for BFD sessions to support draft-ietf-bfd-mib-03.txt.")

ciscoBfdSession04Group = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 137, 3, 1, 7)
)
ciscoBfdSession04Group.setObjects(
      *(("CISCO-IETF-BFD-MIB", "ciscoBfdSessVersionNumber"),
        ("CISCO-IETF-BFD-MIB", "ciscoBfdSessType"),
        ("CISCO-IETF-BFD-MIB", "ciscoBfdSessInterface"),
        ("CISCO-IETF-BFD-MIB", "ciscoBfdSessDiscMapIndex"),
        ("CISCO-IETF-BFD-MIB", "ciscoBfdSessIpMapIndex"))
)
if mibBuilder.loadTexts:
    ciscoBfdSession04Group.setStatus("current")
if mibBuilder.loadTexts:
    ciscoBfdSession04Group.setDescription("Collection of objects needed for BFD sessions to support draft-ietf-bfd-mib-04.txt.")


# Notification objects

ciscoBfdSessUp = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 10, 137, 0, 1)
)
ciscoBfdSessUp.setObjects(
      *(("CISCO-IETF-BFD-MIB", "ciscoBfdSessDiag"),
        ("CISCO-IETF-BFD-MIB", "ciscoBfdSessDiag"))
)
if mibBuilder.loadTexts:
    ciscoBfdSessUp.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoBfdSessUp.setDescription("This notification is generated when the ciscoBfdSessState object for one or more contiguous entries in ciscoBfdSessTable are about to enter the up(4) state from some other state. The included values of ciscoBfdSessDiag MUST both be set equal to this new state (i.e: up(4)). The two instances of ciscoBfdSessDiag in this notification indicate the range of indexes that are affected. Note that all the indexes of the two ends of the range can be derived from the instance identifiers of these two objects. For the cases where a contiguous range of sessions have transitioned into the up(4) state at roughly the same time, the device SHOULD issue a single notification for each range of contiguous indexes in an effort to minimize the emission of a large number of notifications. If a notification has to be issued for just a single ciscoBfdSessEntry, then the instance identifier (and values) of the two ciscoBfdSessDiag objects MUST be the identical.")

ciscoBfdSessDown = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 10, 137, 0, 2)
)
ciscoBfdSessDown.setObjects(
      *(("CISCO-IETF-BFD-MIB", "ciscoBfdSessDiag"),
        ("CISCO-IETF-BFD-MIB", "ciscoBfdSessDiag"))
)
if mibBuilder.loadTexts:
    ciscoBfdSessDown.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoBfdSessDown.setDescription("This notification is generated when the ciscoBfdSessState object for one or more contiguous entries in ciscoBfdSessTable are about to enter the down(2) or adminDown(1) states from some other state. The included values of ciscoBfdSessDiag MUST both be set equal to this new state (i.e: down(2) or adminDown(1)). The two instances of ciscoBfdSessDiag in this notification indicate the range of indexes that are affected. Note that all the indexes of the two ends of the range can be derived from the instance identifiers of these two objects. For cases where a contiguous range of sessions have transitioned into the down(2) or adminDown(1) states at roughly the same time, the device SHOULD issue a single notification for each range of contiguous indexes in an effort to minimize the emission of a large number of notifications. If a notification has to be issued for just a single ciscoBfdSessEntry, then the instance identifier (and values) of the two ciscoBfdSessDiag objects MUST be the identical.")


# Notifications groups

ciscoBfdNotificationGroup = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 137, 3, 1, 4)
)
ciscoBfdNotificationGroup.setObjects(
      *(("CISCO-IETF-BFD-MIB", "ciscoBfdSessUp"),
        ("CISCO-IETF-BFD-MIB", "ciscoBfdSessDown"))
)
if mibBuilder.loadTexts:
    ciscoBfdNotificationGroup.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoBfdNotificationGroup.setDescription("Set of notifications implemented in this module.")


# Agent capabilities


# Module compliance

ciscoBfdModuleFullCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 10, 137, 3, 2, 1)
)
ciscoBfdModuleFullCompliance.setObjects(
      *(("CISCO-IETF-BFD-MIB", "ciscoBfdSessionGroup"),
        ("CISCO-IETF-BFD-MIB", "ciscoBfdSessionPerfGroup"),
        ("CISCO-IETF-BFD-MIB", "ciscoBfdSessionPerfHCGroup"),
        ("CISCO-IETF-BFD-MIB", "ciscoBfdNotificationGroup"))
)
if mibBuilder.loadTexts:
    ciscoBfdModuleFullCompliance.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoBfdModuleFullCompliance.setDescription("Compliance statement for agents that provide full support for CISCO-IETF-BFD-MIB of draft-ietf-bfd-mib-03.txt. Such devices can then be monitored and also be configured using this MIB module. This compliance statement is superceded by ciscoBfdModuleFullComplianceRev2.")

ciscoBfdModuleFullComplianceRev2 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 10, 137, 3, 2, 2)
)
ciscoBfdModuleFullComplianceRev2.setObjects(
      *(("CISCO-IETF-BFD-MIB", "ciscoBfdSession0304Group"),
        ("CISCO-IETF-BFD-MIB", "ciscoBfdSessionPerfGroup"),
        ("CISCO-IETF-BFD-MIB", "ciscoBfdSessionPerfHCGroup"),
        ("CISCO-IETF-BFD-MIB", "ciscoBfdNotificationGroup"),
        ("CISCO-IETF-BFD-MIB", "ciscoBfdSession03Group"),
        ("CISCO-IETF-BFD-MIB", "ciscoBfdSession04Group"))
)
if mibBuilder.loadTexts:
    ciscoBfdModuleFullComplianceRev2.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoBfdModuleFullComplianceRev2.setDescription("Compliance statement for agents that provide full support for CISCO-IETF-BFD-MIB of draft-ietf-bfd-mib-04.txt. Such devices can then be monitored and also be configured using this MIB module.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-IETF-BFD-MIB",
    **{"CiscoBfdSessIndexTC": CiscoBfdSessIndexTC,
       "CiscoBfdInterval": CiscoBfdInterval,
       "CiscoBfdDiag": CiscoBfdDiag,
       "ciscoIetfBfdMIB": ciscoIetfBfdMIB,
       "ciscoBfdNotifications": ciscoBfdNotifications,
       "ciscoBfdSessUp": ciscoBfdSessUp,
       "ciscoBfdSessDown": ciscoBfdSessDown,
       "ciscoBfdObjects": ciscoBfdObjects,
       "ciscoBfdScalarObjects": ciscoBfdScalarObjects,
       "ciscoBfdAdminStatus": ciscoBfdAdminStatus,
       "ciscoBfdVersionNumber": ciscoBfdVersionNumber,
       "ciscoBfdSessNotificationsEnable": ciscoBfdSessNotificationsEnable,
       "ciscoBfdSessTable": ciscoBfdSessTable,
       "ciscoBfdSessEntry": ciscoBfdSessEntry,
       "ciscoBfdSessIndex": ciscoBfdSessIndex,
       "ciscoBfdSessApplicationId": ciscoBfdSessApplicationId,
       "ciscoBfdSessDiscriminator": ciscoBfdSessDiscriminator,
       "ciscoBfdSessRemoteDiscr": ciscoBfdSessRemoteDiscr,
       "ciscoBfdSessUdpPort": ciscoBfdSessUdpPort,
       "ciscoBfdSessState": ciscoBfdSessState,
       "ciscoBfdSessRemoteHeardFlag": ciscoBfdSessRemoteHeardFlag,
       "ciscoBfdSessDiag": ciscoBfdSessDiag,
       "ciscoBfdSessOperMode": ciscoBfdSessOperMode,
       "ciscoBfdSessDemandModeDesiredFlag": ciscoBfdSessDemandModeDesiredFlag,
       "ciscoBfdSessEchoFuncModeDesiredFlag": ciscoBfdSessEchoFuncModeDesiredFlag,
       "ciscoBfdSessControlPlanIndepFlag": ciscoBfdSessControlPlanIndepFlag,
       "ciscoBfdSessAddrType": ciscoBfdSessAddrType,
       "ciscoBfdSessAddr": ciscoBfdSessAddr,
       "ciscoBfdSessDesiredMinTxInterval": ciscoBfdSessDesiredMinTxInterval,
       "ciscoBfdSessReqMinRxInterval": ciscoBfdSessReqMinRxInterval,
       "ciscoBfdSessReqMinEchoRxInterval": ciscoBfdSessReqMinEchoRxInterval,
       "ciscoBfdSessDetectMult": ciscoBfdSessDetectMult,
       "ciscoBfdSessStorType": ciscoBfdSessStorType,
       "ciscoBfdSessRowStatus": ciscoBfdSessRowStatus,
       "ciscoBfdSessAuthPresFlag": ciscoBfdSessAuthPresFlag,
       "ciscoBfdSessAuthenticationType": ciscoBfdSessAuthenticationType,
       "ciscoBfdSessVersionNumber": ciscoBfdSessVersionNumber,
       "ciscoBfdSessType": ciscoBfdSessType,
       "ciscoBfdSessInterface": ciscoBfdSessInterface,
       "ciscoBfdSessPerfTable": ciscoBfdSessPerfTable,
       "ciscoBfdSessPerfEntry": ciscoBfdSessPerfEntry,
       "ciscoBfdSessPerfPktIn": ciscoBfdSessPerfPktIn,
       "ciscoBfdSessPerfPktOut": ciscoBfdSessPerfPktOut,
       "ciscoBfdSessUpTime": ciscoBfdSessUpTime,
       "ciscoBfdSessPerfLastSessDownTime": ciscoBfdSessPerfLastSessDownTime,
       "ciscoBfdSessPerfLastCommLostDiag": ciscoBfdSessPerfLastCommLostDiag,
       "ciscoBfdSessPerfSessUpCount": ciscoBfdSessPerfSessUpCount,
       "ciscoBfdSessPerfDiscTime": ciscoBfdSessPerfDiscTime,
       "ciscoBfdSessPerfPktInHC": ciscoBfdSessPerfPktInHC,
       "ciscoBfdSessPerfPktOutHC": ciscoBfdSessPerfPktOutHC,
       "ciscoBfdSessMapTable": ciscoBfdSessMapTable,
       "ciscoBfdSessMapEntry": ciscoBfdSessMapEntry,
       "ciscoBfdSessMapBfdIndex": ciscoBfdSessMapBfdIndex,
       "ciscoBfdSessDiscMapTable": ciscoBfdSessDiscMapTable,
       "ciscoBfdSessDiscMapEntry": ciscoBfdSessDiscMapEntry,
       "ciscoBfdSessDiscMapIndex": ciscoBfdSessDiscMapIndex,
       "ciscoBfdSessIpMapTable": ciscoBfdSessIpMapTable,
       "ciscoBfdSessIpMapEntry": ciscoBfdSessIpMapEntry,
       "ciscoBfdSessIpMapIndex": ciscoBfdSessIpMapIndex,
       "ciscoBfdConformance": ciscoBfdConformance,
       "ciscoBfdGroups": ciscoBfdGroups,
       "ciscoBfdSessionGroup": ciscoBfdSessionGroup,
       "ciscoBfdSessionPerfGroup": ciscoBfdSessionPerfGroup,
       "ciscoBfdSessionPerfHCGroup": ciscoBfdSessionPerfHCGroup,
       "ciscoBfdNotificationGroup": ciscoBfdNotificationGroup,
       "ciscoBfdSession0304Group": ciscoBfdSession0304Group,
       "ciscoBfdSession03Group": ciscoBfdSession03Group,
       "ciscoBfdSession04Group": ciscoBfdSession04Group,
       "ciscoBfdCompliances": ciscoBfdCompliances,
       "ciscoBfdModuleFullCompliance": ciscoBfdModuleFullCompliance,
       "ciscoBfdModuleFullComplianceRev2": ciscoBfdModuleFullComplianceRev2}
)
