# SNMP MIB module (CISCO-GPRS-GTP-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-GPRS-GTP-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:30:02 2026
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

ciscoGprsGtpMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 48)
)
if mibBuilder.loadTexts:
    ciscoGprsGtpMIB.setRevisions(
        ("2005-09-19 00:00",
         "2001-07-30 00:00",
         "2001-03-08 00:00",
         "1999-07-12 00:00")
    )
if mibBuilder.loadTexts:
    ciscoGprsGtpMIB.setLastUpdated("200509190000Z")
if mibBuilder.loadTexts:
    ciscoGprsGtpMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoGprsGtpMIB.setContactInfo(" Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-gprs@cisco.com")
if mibBuilder.loadTexts:
    ciscoGprsGtpMIB.setDescription("The MIB Module for managing the General Packet Radio Service(GPRS) Tunnelling Protocol(GTP) on Gateway GPRS Support Node (GGSN) and Serving GPRS Support Node(SGSN).")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_CiscoGprsGtpMIBObjects_ObjectIdentity = ObjectIdentity
ciscoGprsGtpMIBObjects = _CiscoGprsGtpMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 48, 1)
)
_CiscoGprsGtpConfig_ObjectIdentity = ObjectIdentity
ciscoGprsGtpConfig = _CiscoGprsGtpConfig_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 48, 1, 1)
)
_CgprsGtpGeneralConfig_ObjectIdentity = ObjectIdentity
cgprsGtpGeneralConfig = _CgprsGtpGeneralConfig_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 48, 1, 1, 1)
)


class _CgprsGtpT3TunnelTimer_Type(Integer32):
    """Custom type cgprsGtpT3TunnelTimer based on Integer32"""
    defaultValue = 20

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 180),
    )


_CgprsGtpT3TunnelTimer_Type.__name__ = "Integer32"
_CgprsGtpT3TunnelTimer_Object = MibScalar
cgprsGtpT3TunnelTimer = _CgprsGtpT3TunnelTimer_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 48, 1, 1, 1, 1),
    _CgprsGtpT3TunnelTimer_Type()
)
cgprsGtpT3TunnelTimer.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cgprsGtpT3TunnelTimer.setStatus("obsolete")
if mibBuilder.loadTexts:
    cgprsGtpT3TunnelTimer.setUnits("seconds")
if mibBuilder.loadTexts:
    cgprsGtpT3TunnelTimer.setReference("ETSI GSM 04.08. ")
if mibBuilder.loadTexts:
    cgprsGtpT3TunnelTimer.setDescription("The T3-TUNNEL timer for mobility management. This timer is started by the 'Old SGSN'. Whilst the timer is running, the T-PDUs received by the 'Old SGSN' (from the GGSN), and any buffered T-PDUs are forwarded to the 'New SGSN'. ")


class _CgprsGtpT3ResponseTimer_Type(Integer32):
    """Custom type cgprsGtpT3ResponseTimer based on Integer32"""
    defaultValue = 1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 60),
    )


_CgprsGtpT3ResponseTimer_Type.__name__ = "Integer32"
_CgprsGtpT3ResponseTimer_Object = MibScalar
cgprsGtpT3ResponseTimer = _CgprsGtpT3ResponseTimer_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 48, 1, 1, 1, 2),
    _CgprsGtpT3ResponseTimer_Type()
)
cgprsGtpT3ResponseTimer.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cgprsGtpT3ResponseTimer.setStatus("obsolete")
if mibBuilder.loadTexts:
    cgprsGtpT3ResponseTimer.setUnits("seconds")
if mibBuilder.loadTexts:
    cgprsGtpT3ResponseTimer.setReference("ETSI GSM 04.08. ")
if mibBuilder.loadTexts:
    cgprsGtpT3ResponseTimer.setDescription("The T3-RESPONSE timer for retransmission. This timer is started by GGSN, upon the transmission of a signalling request message; it is used for message retransmission purposes, in the event that no response is received by the time the timer expires. Note that the total wait time (cgprsGtpT3ResponseTimer*cgprsGtpN3Requests) must be shorter than the Mobile System (MS) wait time between retries of Attach and RA Updates; The product of cgprsGtpT3ResponseTimer and cgprsGtpN3requests must be less than the minimum value of the Attach Timer(T3310) and the Routing Area Update timer(T3330). The cgprsGtpT3ResponseTimer timer, according to the standards, recommends an adaptive back-off mechanism, using increasing values, e.g., 1, 2, 4, and 8 seconds.")


class _CgprsGtpN3Request_Type(Integer32):
    """Custom type cgprsGtpN3Request based on Integer32"""
    defaultValue = 5

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 20),
    )


_CgprsGtpN3Request_Type.__name__ = "Integer32"
_CgprsGtpN3Request_Object = MibScalar
cgprsGtpN3Request = _CgprsGtpN3Request_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 48, 1, 1, 1, 3),
    _CgprsGtpN3Request_Type()
)
cgprsGtpN3Request.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cgprsGtpN3Request.setStatus("obsolete")
if mibBuilder.loadTexts:
    cgprsGtpN3Request.setUnits("messages")
if mibBuilder.loadTexts:
    cgprsGtpN3Request.setDescription("The N3-REQUESTS value. Maximum number of times a signalling request message is retransmitted in the event of no corresponding response message. ")


class _CgprsGtpN3BufferSize_Type(Integer32):
    """Custom type cgprsGtpN3BufferSize based on Integer32"""
    defaultValue = 8192

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65535),
    )


_CgprsGtpN3BufferSize_Type.__name__ = "Integer32"
_CgprsGtpN3BufferSize_Object = MibScalar
cgprsGtpN3BufferSize = _CgprsGtpN3BufferSize_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 48, 1, 1, 1, 4),
    _CgprsGtpN3BufferSize_Type()
)
cgprsGtpN3BufferSize.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cgprsGtpN3BufferSize.setStatus("obsolete")
if mibBuilder.loadTexts:
    cgprsGtpN3BufferSize.setUnits("bytes")
if mibBuilder.loadTexts:
    cgprsGtpN3BufferSize.setDescription("The N3-BUFFER-SIZE value. This is the size of the receive buffer for G-PDUs and signalling request messages. If a packet arrives with more data bytes then the receive buffer can contain, the excess bytes will be discarded.")


class _CgprsGtpEchoRequestTimer_Type(Integer32):
    """Custom type cgprsGtpEchoRequestTimer based on Integer32"""
    defaultValue = 60

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(60, 300),
    )


_CgprsGtpEchoRequestTimer_Type.__name__ = "Integer32"
_CgprsGtpEchoRequestTimer_Object = MibScalar
cgprsGtpEchoRequestTimer = _CgprsGtpEchoRequestTimer_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 48, 1, 1, 1, 5),
    _CgprsGtpEchoRequestTimer_Type()
)
cgprsGtpEchoRequestTimer.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cgprsGtpEchoRequestTimer.setStatus("obsolete")
if mibBuilder.loadTexts:
    cgprsGtpEchoRequestTimer.setUnits("seconds")
if mibBuilder.loadTexts:
    cgprsGtpEchoRequestTimer.setDescription("The time interval to transmit 'Echo Request' message. 'Echo Response' message is normally received in response to 'Echo Request' message. In the event of no response to the 'Echo Request' message, a notification is generated identifying the peer GSN (i.e. cgprsGtpGSNid ), which fails to respond.")


class _CgprsGtpGSNTotalBandwidthResrc_Type(Integer32):
    """Custom type cgprsGtpGSNTotalBandwidthResrc based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 3000),
    )


_CgprsGtpGSNTotalBandwidthResrc_Type.__name__ = "Integer32"
_CgprsGtpGSNTotalBandwidthResrc_Object = MibScalar
cgprsGtpGSNTotalBandwidthResrc = _CgprsGtpGSNTotalBandwidthResrc_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 48, 1, 1, 1, 6),
    _CgprsGtpGSNTotalBandwidthResrc_Type()
)
cgprsGtpGSNTotalBandwidthResrc.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cgprsGtpGSNTotalBandwidthResrc.setStatus("obsolete")
if mibBuilder.loadTexts:
    cgprsGtpGSNTotalBandwidthResrc.setUnits("bits/sec")
if mibBuilder.loadTexts:
    cgprsGtpGSNTotalBandwidthResrc.setDescription("The total amount of bandwidth resource on the GGSN. ")


class _CgprsGtpMaxNumPDPCxts_Type(Integer32):
    """Custom type cgprsGtpMaxNumPDPCxts based on Integer32"""
    defaultValue = 45000

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 1000000),
    )


_CgprsGtpMaxNumPDPCxts_Type.__name__ = "Integer32"
_CgprsGtpMaxNumPDPCxts_Object = MibScalar
cgprsGtpMaxNumPDPCxts = _CgprsGtpMaxNumPDPCxts_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 48, 1, 1, 1, 7),
    _CgprsGtpMaxNumPDPCxts_Type()
)
cgprsGtpMaxNumPDPCxts.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cgprsGtpMaxNumPDPCxts.setStatus("obsolete")
if mibBuilder.loadTexts:
    cgprsGtpMaxNumPDPCxts.setUnits("PDP contexts")
if mibBuilder.loadTexts:
    cgprsGtpMaxNumPDPCxts.setDescription("The Maximum number of PDP contexts allowed. The PDP context contains the Session Management parameters that are necessary to transfer between SGSNs at the Inter SGSN Routeing Update procedure.")


class _CgprsGtpDroppedPktsMonTime_Type(Integer32):
    """Custom type cgprsGtpDroppedPktsMonTime based on Integer32"""
    defaultValue = 300

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_CgprsGtpDroppedPktsMonTime_Type.__name__ = "Integer32"
_CgprsGtpDroppedPktsMonTime_Object = MibScalar
cgprsGtpDroppedPktsMonTime = _CgprsGtpDroppedPktsMonTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 48, 1, 1, 1, 8),
    _CgprsGtpDroppedPktsMonTime_Type()
)
cgprsGtpDroppedPktsMonTime.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cgprsGtpDroppedPktsMonTime.setStatus("obsolete")
if mibBuilder.loadTexts:
    cgprsGtpDroppedPktsMonTime.setUnits("seconds")
if mibBuilder.loadTexts:
    cgprsGtpDroppedPktsMonTime.setDescription("The time duration for monitoring the excessive rate at which packets are dropped by the GSN due to unknown GTP header problem.")


class _CgprsGtpNoRespToEchoNotifEnable_Type(TruthValue):
    """Custom type cgprsGtpNoRespToEchoNotifEnable based on TruthValue"""
    defaultValue = 1


_CgprsGtpNoRespToEchoNotifEnable_Type.__name__ = "TruthValue"
_CgprsGtpNoRespToEchoNotifEnable_Object = MibScalar
cgprsGtpNoRespToEchoNotifEnable = _CgprsGtpNoRespToEchoNotifEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 48, 1, 1, 1, 9),
    _CgprsGtpNoRespToEchoNotifEnable_Type()
)
cgprsGtpNoRespToEchoNotifEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cgprsGtpNoRespToEchoNotifEnable.setStatus("obsolete")
if mibBuilder.loadTexts:
    cgprsGtpNoRespToEchoNotifEnable.setDescription("The object indicates whether the system produces the cgprsGtpGSNEchoFailedNotif. A false value will prevent the cgprsGtpGSNEchoFailedNotif from being generated by this system. ")


class _CgprsGtpPDPCxtActRejNotifEnable_Type(TruthValue):
    """Custom type cgprsGtpPDPCxtActRejNotifEnable based on TruthValue"""
    defaultValue = 1


_CgprsGtpPDPCxtActRejNotifEnable_Type.__name__ = "TruthValue"
_CgprsGtpPDPCxtActRejNotifEnable_Object = MibScalar
cgprsGtpPDPCxtActRejNotifEnable = _CgprsGtpPDPCxtActRejNotifEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 48, 1, 1, 1, 10),
    _CgprsGtpPDPCxtActRejNotifEnable_Type()
)
cgprsGtpPDPCxtActRejNotifEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cgprsGtpPDPCxtActRejNotifEnable.setStatus("obsolete")
if mibBuilder.loadTexts:
    cgprsGtpPDPCxtActRejNotifEnable.setDescription("The object indicates whether the system produces the cgprsGtpPDPCxtActivationRejNotif.A false value will prevent the cgprsGtpPDPCxtActivationRejNotif from being generated by this system. ")
_CgprsGtpGgsnConfig_ObjectIdentity = ObjectIdentity
cgprsGtpGgsnConfig = _CgprsGtpGgsnConfig_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 48, 1, 1, 2)
)


class _CgprsGtpAPNAddrAllocMethodGlobDef_Type(Integer32):
    """Custom type cgprsGtpAPNAddrAllocMethodGlobDef based on Integer32"""
    defaultValue = 3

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
        *(("radius", 1),
          ("dhcp", 2),
          ("disable", 3),
          ("notconfig", 4))
    )


_CgprsGtpAPNAddrAllocMethodGlobDef_Type.__name__ = "Integer32"
_CgprsGtpAPNAddrAllocMethodGlobDef_Object = MibScalar
cgprsGtpAPNAddrAllocMethodGlobDef = _CgprsGtpAPNAddrAllocMethodGlobDef_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 48, 1, 1, 2, 1),
    _CgprsGtpAPNAddrAllocMethodGlobDef_Type()
)
cgprsGtpAPNAddrAllocMethodGlobDef.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cgprsGtpAPNAddrAllocMethodGlobDef.setStatus("obsolete")
if mibBuilder.loadTexts:
    cgprsGtpAPNAddrAllocMethodGlobDef.setDescription(" The global default value of APN address allocation method. Individual APN address allocation method configuration overrides global default value. ")
_CgprsGtpChargingGWTable_Object = MibTable
cgprsGtpChargingGWTable = _CgprsGtpChargingGWTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 48, 1, 1, 2, 2)
)
if mibBuilder.loadTexts:
    cgprsGtpChargingGWTable.setStatus("obsolete")
if mibBuilder.loadTexts:
    cgprsGtpChargingGWTable.setReference(" ETSI GSM 10.17 - Charging in GPRS. ")
if mibBuilder.loadTexts:
    cgprsGtpChargingGWTable.setDescription(" Charging Gateway table. Charging information in GPRS is collected for each MS by SGSNs and GGSNs that are serving the MS. The information that the operator uses to generate the bill to a subscriber is operator-specific, such as usage of the radio interface, PDP addresses, duration of PDP context, usage of general GPRS resources, location of MS, traffic distination, usage of external data network and so on. Charging Gateways act as a storage buffer for real time Charging Data Record (CDR) collection. It provides the CDRs to the billing system. Charging Gateway Table lists all the charging gateways and their operational states. Backup charging gateway type is not allowed if there is no primary charging gateway type entry in the table. In addition, there is only one primary charging gateway entry. ")
_CgprsGtpChargingGWEntry_Object = MibTableRow
cgprsGtpChargingGWEntry = _CgprsGtpChargingGWEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 48, 1, 1, 2, 2, 1)
)
cgprsGtpChargingGWEntry.setIndexNames(
    (0, "CISCO-GPRS-GTP-MIB", "cgprsGtpChargingGWid"),
)
if mibBuilder.loadTexts:
    cgprsGtpChargingGWEntry.setStatus("obsolete")
if mibBuilder.loadTexts:
    cgprsGtpChargingGWEntry.setDescription("Charging Gateway entry. ")
_CgprsGtpChargingGWid_Type = IpAddress
_CgprsGtpChargingGWid_Object = MibTableColumn
cgprsGtpChargingGWid = _CgprsGtpChargingGWid_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 48, 1, 1, 2, 2, 1, 1),
    _CgprsGtpChargingGWid_Type()
)
cgprsGtpChargingGWid.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cgprsGtpChargingGWid.setStatus("obsolete")
if mibBuilder.loadTexts:
    cgprsGtpChargingGWid.setDescription(" The IP address that is used to identify the unique charging gateway. ")


class _CgprsGtpChargingGWName_Type(DisplayString):
    """Custom type cgprsGtpChargingGWName based on DisplayString"""
    defaultValue = OctetString("")


_CgprsGtpChargingGWName_Type.__name__ = "DisplayString"
_CgprsGtpChargingGWName_Object = MibTableColumn
cgprsGtpChargingGWName = _CgprsGtpChargingGWName_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 48, 1, 1, 2, 2, 1, 2),
    _CgprsGtpChargingGWName_Type()
)
cgprsGtpChargingGWName.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgprsGtpChargingGWName.setStatus("obsolete")
if mibBuilder.loadTexts:
    cgprsGtpChargingGWName.setDescription("The name of the charging gateway. ")


class _CgprsGtpChargingGWType_Type(Integer32):
    """Custom type cgprsGtpChargingGWType based on Integer32"""
    defaultValue = 1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("primary", 1),
          ("backup", 2))
    )


_CgprsGtpChargingGWType_Type.__name__ = "Integer32"
_CgprsGtpChargingGWType_Object = MibTableColumn
cgprsGtpChargingGWType = _CgprsGtpChargingGWType_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 48, 1, 1, 2, 2, 1, 3),
    _CgprsGtpChargingGWType_Type()
)
cgprsGtpChargingGWType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgprsGtpChargingGWType.setStatus("obsolete")
if mibBuilder.loadTexts:
    cgprsGtpChargingGWType.setDescription("The type of the charging gateway. The object can ge set to 'primary' if the gateway is a primary charging gateway. One primary charging gateway and one backup charging gateway are allowed for the system to work properly. ")


class _CgprsGtpChargingGWOperState_Type(Integer32):
    """Custom type cgprsGtpChargingGWOperState based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("up", 1),
          ("down", 2),
          ("unknown", 3))
    )


_CgprsGtpChargingGWOperState_Type.__name__ = "Integer32"
_CgprsGtpChargingGWOperState_Object = MibTableColumn
cgprsGtpChargingGWOperState = _CgprsGtpChargingGWOperState_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 48, 1, 1, 2, 2, 1, 4),
    _CgprsGtpChargingGWOperState_Type()
)
cgprsGtpChargingGWOperState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgprsGtpChargingGWOperState.setStatus("obsolete")
if mibBuilder.loadTexts:
    cgprsGtpChargingGWOperState.setDescription("The operation state of the charging gateway. 'up' is when the charging gateway is up. 'down' is when the charging gateway is down. 'unknown' is when the charging gateway state can not be determined, such as during the time between it is configured and actual state is detected as functional.")


class _CgprsGtpChargingGWNotifEnable_Type(TruthValue):
    """Custom type cgprsGtpChargingGWNotifEnable based on TruthValue"""
    defaultValue = 1


_CgprsGtpChargingGWNotifEnable_Type.__name__ = "TruthValue"
_CgprsGtpChargingGWNotifEnable_Object = MibTableColumn
cgprsGtpChargingGWNotifEnable = _CgprsGtpChargingGWNotifEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 48, 1, 1, 2, 2, 1, 5),
    _CgprsGtpChargingGWNotifEnable_Type()
)
cgprsGtpChargingGWNotifEnable.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgprsGtpChargingGWNotifEnable.setStatus("obsolete")
if mibBuilder.loadTexts:
    cgprsGtpChargingGWNotifEnable.setDescription("The object indicates whether the system produces the cgprsGtpChargingGWNotif. A false value will prevent the cgprsGtpChargingGWUpDownNotif from being generated by this system. ")
_CgprsGtpChargingGWRowStatus_Type = RowStatus
_CgprsGtpChargingGWRowStatus_Object = MibTableColumn
cgprsGtpChargingGWRowStatus = _CgprsGtpChargingGWRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 48, 1, 1, 2, 2, 1, 6),
    _CgprsGtpChargingGWRowStatus_Type()
)
cgprsGtpChargingGWRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgprsGtpChargingGWRowStatus.setStatus("obsolete")
if mibBuilder.loadTexts:
    cgprsGtpChargingGWRowStatus.setDescription("This object is used to create a new row or modify or delete an existing row in this table. ")
_CgprsGtpAPNTable_Object = MibTable
cgprsGtpAPNTable = _CgprsGtpAPNTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 48, 1, 1, 2, 3)
)
if mibBuilder.loadTexts:
    cgprsGtpAPNTable.setStatus("obsolete")
if mibBuilder.loadTexts:
    cgprsGtpAPNTable.setDescription(" The table of Access Point Name (APN). APN is the information relayed by the SGSN to the GGSN, that is used by the GGSN to differentiate between accesses to different external packet data networks using the same PDP type. APN is uniquely identified by its name. ")
_CgprsGtpAPNEntry_Object = MibTableRow
cgprsGtpAPNEntry = _CgprsGtpAPNEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 48, 1, 1, 2, 3, 1)
)
cgprsGtpAPNEntry.setIndexNames(
    (0, "CISCO-GPRS-GTP-MIB", "cgprsGtpAPNId"),
)
if mibBuilder.loadTexts:
    cgprsGtpAPNEntry.setStatus("obsolete")
if mibBuilder.loadTexts:
    cgprsGtpAPNEntry.setDescription("APN entry that contains APN name and method of ip address allocation. Ip address for a MS can be allocated from external DHCP server, or local ip address pool, or static, depends on configuration.")


class _CgprsGtpAPNId_Type(Integer32):
    """Custom type cgprsGtpAPNId based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_CgprsGtpAPNId_Type.__name__ = "Integer32"
_CgprsGtpAPNId_Object = MibTableColumn
cgprsGtpAPNId = _CgprsGtpAPNId_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 48, 1, 1, 2, 3, 1, 1),
    _CgprsGtpAPNId_Type()
)
cgprsGtpAPNId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cgprsGtpAPNId.setStatus("obsolete")
if mibBuilder.loadTexts:
    cgprsGtpAPNId.setDescription(" APN index. ")
_CgprsGtpAPNName_Type = DisplayString
_CgprsGtpAPNName_Object = MibTableColumn
cgprsGtpAPNName = _CgprsGtpAPNName_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 48, 1, 1, 2, 3, 1, 2),
    _CgprsGtpAPNName_Type()
)
cgprsGtpAPNName.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgprsGtpAPNName.setStatus("obsolete")
if mibBuilder.loadTexts:
    cgprsGtpAPNName.setDescription(" APN name. ")


class _CgprsGtpAPNAddrAllocMethod_Type(Integer32):
    """Custom type cgprsGtpAPNAddrAllocMethod based on Integer32"""
    defaultValue = 3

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
        *(("radius", 1),
          ("dhcp", 2),
          ("disable", 3),
          ("notconfig", 4))
    )


_CgprsGtpAPNAddrAllocMethod_Type.__name__ = "Integer32"
_CgprsGtpAPNAddrAllocMethod_Object = MibTableColumn
cgprsGtpAPNAddrAllocMethod = _CgprsGtpAPNAddrAllocMethod_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 48, 1, 1, 2, 3, 1, 3),
    _CgprsGtpAPNAddrAllocMethod_Type()
)
cgprsGtpAPNAddrAllocMethod.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgprsGtpAPNAddrAllocMethod.setStatus("obsolete")
if mibBuilder.loadTexts:
    cgprsGtpAPNAddrAllocMethod.setDescription(" APN ip address allocation method. Default is to use global default setting. ")
_CgprsGtpAPNRowStatus_Type = RowStatus
_CgprsGtpAPNRowStatus_Object = MibTableColumn
cgprsGtpAPNRowStatus = _CgprsGtpAPNRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 48, 1, 1, 2, 3, 1, 4),
    _CgprsGtpAPNRowStatus_Type()
)
cgprsGtpAPNRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgprsGtpAPNRowStatus.setStatus("obsolete")
if mibBuilder.loadTexts:
    cgprsGtpAPNRowStatus.setDescription("This object is used to create a new row or modify or delete an existing row in this table. ")
_CiscoGprsGtpStats_ObjectIdentity = ObjectIdentity
ciscoGprsGtpStats = _CiscoGprsGtpStats_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 48, 1, 2)
)
_CgprsGtpGeneralStats_ObjectIdentity = ObjectIdentity
cgprsGtpGeneralStats = _CgprsGtpGeneralStats_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 48, 1, 2, 1)
)
_CgprsGtpCurRxPacketQueueSize_Type = Gauge32
_CgprsGtpCurRxPacketQueueSize_Object = MibScalar
cgprsGtpCurRxPacketQueueSize = _CgprsGtpCurRxPacketQueueSize_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 48, 1, 2, 1, 1),
    _CgprsGtpCurRxPacketQueueSize_Type()
)
cgprsGtpCurRxPacketQueueSize.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgprsGtpCurRxPacketQueueSize.setStatus("obsolete")
if mibBuilder.loadTexts:
    cgprsGtpCurRxPacketQueueSize.setUnits("packets")
if mibBuilder.loadTexts:
    cgprsGtpCurRxPacketQueueSize.setDescription("The current size of the Rx Packet Queue on the GSN node (for data received from the APN, on the Gi interface). ")
_CgprsGtpCurActivatedPDPCxtsCnt_Type = Gauge32
_CgprsGtpCurActivatedPDPCxtsCnt_Object = MibScalar
cgprsGtpCurActivatedPDPCxtsCnt = _CgprsGtpCurActivatedPDPCxtsCnt_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 48, 1, 2, 1, 2),
    _CgprsGtpCurActivatedPDPCxtsCnt_Type()
)
cgprsGtpCurActivatedPDPCxtsCnt.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgprsGtpCurActivatedPDPCxtsCnt.setStatus("obsolete")
if mibBuilder.loadTexts:
    cgprsGtpCurActivatedPDPCxtsCnt.setUnits("PDP contexts")
if mibBuilder.loadTexts:
    cgprsGtpCurActivatedPDPCxtsCnt.setDescription("The current number of PDP contexts established on the GSN node.")
_CgprsGtpCurUnexpRxGpduCnt_Type = Counter32
_CgprsGtpCurUnexpRxGpduCnt_Object = MibScalar
cgprsGtpCurUnexpRxGpduCnt = _CgprsGtpCurUnexpRxGpduCnt_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 48, 1, 2, 1, 3),
    _CgprsGtpCurUnexpRxGpduCnt_Type()
)
cgprsGtpCurUnexpRxGpduCnt.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgprsGtpCurUnexpRxGpduCnt.setStatus("obsolete")
if mibBuilder.loadTexts:
    cgprsGtpCurUnexpRxGpduCnt.setUnits("PDUs")
if mibBuilder.loadTexts:
    cgprsGtpCurUnexpRxGpduCnt.setDescription("The total number of G-PDUs received from a SGSN for a non-existing or an inactive PDP context since system startup. ")
_CgprsGtpCurRejPDPCxtActivationCnt_Type = Counter32
_CgprsGtpCurRejPDPCxtActivationCnt_Object = MibScalar
cgprsGtpCurRejPDPCxtActivationCnt = _CgprsGtpCurRejPDPCxtActivationCnt_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 48, 1, 2, 1, 4),
    _CgprsGtpCurRejPDPCxtActivationCnt_Type()
)
cgprsGtpCurRejPDPCxtActivationCnt.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgprsGtpCurRejPDPCxtActivationCnt.setStatus("obsolete")
if mibBuilder.loadTexts:
    cgprsGtpCurRejPDPCxtActivationCnt.setUnits("PDP contexts")
if mibBuilder.loadTexts:
    cgprsGtpCurRejPDPCxtActivationCnt.setDescription("The total number of Rejected PDP Context activation, due to an overload or other abnormal conditions since system startup. ")
_CgprsGtpTotalPktsDropped_Type = Counter32
_CgprsGtpTotalPktsDropped_Object = MibScalar
cgprsGtpTotalPktsDropped = _CgprsGtpTotalPktsDropped_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 48, 1, 2, 1, 5),
    _CgprsGtpTotalPktsDropped_Type()
)
cgprsGtpTotalPktsDropped.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgprsGtpTotalPktsDropped.setStatus("obsolete")
if mibBuilder.loadTexts:
    cgprsGtpTotalPktsDropped.setUnits("packets")
if mibBuilder.loadTexts:
    cgprsGtpTotalPktsDropped.setDescription("Total number of packets dropped due to unknown GTP header, since system is up. ")


class _CgprsGtpDroppedPktsTimeFrame_Type(Integer32):
    """Custom type cgprsGtpDroppedPktsTimeFrame based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_CgprsGtpDroppedPktsTimeFrame_Type.__name__ = "Integer32"
_CgprsGtpDroppedPktsTimeFrame_Object = MibScalar
cgprsGtpDroppedPktsTimeFrame = _CgprsGtpDroppedPktsTimeFrame_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 48, 1, 2, 1, 6),
    _CgprsGtpDroppedPktsTimeFrame_Type()
)
cgprsGtpDroppedPktsTimeFrame.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgprsGtpDroppedPktsTimeFrame.setStatus("obsolete")
if mibBuilder.loadTexts:
    cgprsGtpDroppedPktsTimeFrame.setUnits("seconds")
if mibBuilder.loadTexts:
    cgprsGtpDroppedPktsTimeFrame.setDescription("The time frame within which the number GTP packets, defined by cgprsGtpDroppedPktsCnt, are dropped. ")
_CgprsGtpDroppedPktsCnt_Type = Counter32
_CgprsGtpDroppedPktsCnt_Object = MibScalar
cgprsGtpDroppedPktsCnt = _CgprsGtpDroppedPktsCnt_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 48, 1, 2, 1, 7),
    _CgprsGtpDroppedPktsCnt_Type()
)
cgprsGtpDroppedPktsCnt.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgprsGtpDroppedPktsCnt.setStatus("obsolete")
if mibBuilder.loadTexts:
    cgprsGtpDroppedPktsCnt.setDescription("The number of packets dropped by GTPwithin cgprsGtpDroppedPktsTimeFrame. ")
_CgprsGtpCurMTForPremiumQos_Type = Gauge32
_CgprsGtpCurMTForPremiumQos_Object = MibScalar
cgprsGtpCurMTForPremiumQos = _CgprsGtpCurMTForPremiumQos_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 48, 1, 2, 1, 8),
    _CgprsGtpCurMTForPremiumQos_Type()
)
cgprsGtpCurMTForPremiumQos.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgprsGtpCurMTForPremiumQos.setStatus("obsolete")
if mibBuilder.loadTexts:
    cgprsGtpCurMTForPremiumQos.setUnits("bits/sec")
if mibBuilder.loadTexts:
    cgprsGtpCurMTForPremiumQos.setDescription("The mean throughput for premium class QOS users on the GSN. ")
_CgprsGtpCurMTForNormalQos_Type = Gauge32
_CgprsGtpCurMTForNormalQos_Object = MibScalar
cgprsGtpCurMTForNormalQos = _CgprsGtpCurMTForNormalQos_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 48, 1, 2, 1, 9),
    _CgprsGtpCurMTForNormalQos_Type()
)
cgprsGtpCurMTForNormalQos.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgprsGtpCurMTForNormalQos.setStatus("obsolete")
if mibBuilder.loadTexts:
    cgprsGtpCurMTForNormalQos.setUnits("bits/sec")
if mibBuilder.loadTexts:
    cgprsGtpCurMTForNormalQos.setDescription("The mean throughput for normal class QOS users on the GSN. ")
_CgprsGtpCurMTForBestEffortQos_Type = Gauge32
_CgprsGtpCurMTForBestEffortQos_Object = MibScalar
cgprsGtpCurMTForBestEffortQos = _CgprsGtpCurMTForBestEffortQos_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 48, 1, 2, 1, 10),
    _CgprsGtpCurMTForBestEffortQos_Type()
)
cgprsGtpCurMTForBestEffortQos.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgprsGtpCurMTForBestEffortQos.setStatus("obsolete")
if mibBuilder.loadTexts:
    cgprsGtpCurMTForBestEffortQos.setUnits("bits/sec")
if mibBuilder.loadTexts:
    cgprsGtpCurMTForBestEffortQos.setDescription("The mean throughput for a 'best effort' class QOS users on the GSN. ")
_CgprsGtpCurGSNBandwidthResrcUsed_Type = Gauge32
_CgprsGtpCurGSNBandwidthResrcUsed_Object = MibScalar
cgprsGtpCurGSNBandwidthResrcUsed = _CgprsGtpCurGSNBandwidthResrcUsed_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 48, 1, 2, 1, 11),
    _CgprsGtpCurGSNBandwidthResrcUsed_Type()
)
cgprsGtpCurGSNBandwidthResrcUsed.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgprsGtpCurGSNBandwidthResrcUsed.setStatus("obsolete")
if mibBuilder.loadTexts:
    cgprsGtpCurGSNBandwidthResrcUsed.setUnits("bits/sec")
if mibBuilder.loadTexts:
    cgprsGtpCurGSNBandwidthResrcUsed.setDescription("The current amount of bandwidth resource used on the GSN. The current amount of bandwidth resource available on GSN can be obtained by deducting the value of this object from the value of the object cgprsGtpGSNTotalBandwidthResrc. ")
_CgprsGtpGSNTable_Object = MibTable
cgprsGtpGSNTable = _CgprsGtpGSNTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 48, 1, 2, 1, 12)
)
if mibBuilder.loadTexts:
    cgprsGtpGSNTable.setStatus("obsolete")
if mibBuilder.loadTexts:
    cgprsGtpGSNTable.setDescription(" GSN peer table. The SGSN-GGSN peer relationship is established as following: o A table in DNS listing the APN and corresponding ip address of GGSN. o When Mobile System (MS) wants service, it sends packets to a SGSN with specific APN. o SGSN asks DNS for ip address of a GGSN that service this APN. o DHCP returns a GGSN. o SGSN requires a path to the GGSN using GTP protocol. o The SGSN and GGSN peer maintains path by sending echo request message to each other. If one side fails in echo reply for certain times, the other side will send a trap to NMS. Note: o Multiple-Multiple peer relationship, i.e. a SGSN have multiple GGSN as peers, while a GGSN have multiple SGSN peers, depending on routing path. o Path is kept in database. ")
_CgprsGtpGSNEntry_Object = MibTableRow
cgprsGtpGSNEntry = _CgprsGtpGSNEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 48, 1, 2, 1, 12, 1)
)
cgprsGtpGSNEntry.setIndexNames(
    (0, "CISCO-GPRS-GTP-MIB", "cgprsGtpGSNid"),
)
if mibBuilder.loadTexts:
    cgprsGtpGSNEntry.setStatus("obsolete")
if mibBuilder.loadTexts:
    cgprsGtpGSNEntry.setDescription("GSN entry. The entry is created when a path between a GGSN and SGSN is setup and the end point of the path (either GGSN or SGSN) is not listed in the GSN peer table yet. The entry is deleted when the path is released, or echo test message on the path times out after certain retry number defined as cgprsGtpN3Request. ")
_CgprsGtpGSNid_Type = IpAddress
_CgprsGtpGSNid_Object = MibTableColumn
cgprsGtpGSNid = _CgprsGtpGSNid_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 48, 1, 2, 1, 12, 1, 1),
    _CgprsGtpGSNid_Type()
)
cgprsGtpGSNid.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cgprsGtpGSNid.setStatus("obsolete")
if mibBuilder.loadTexts:
    cgprsGtpGSNid.setDescription("Ip address that uniquely identify a GSN node. ")
_CgprsGtpGSNEchoFailedNotifCnt_Type = Counter32
_CgprsGtpGSNEchoFailedNotifCnt_Object = MibTableColumn
cgprsGtpGSNEchoFailedNotifCnt = _CgprsGtpGSNEchoFailedNotifCnt_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 48, 1, 2, 1, 12, 1, 2),
    _CgprsGtpGSNEchoFailedNotifCnt_Type()
)
cgprsGtpGSNEchoFailedNotifCnt.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgprsGtpGSNEchoFailedNotifCnt.setStatus("obsolete")
if mibBuilder.loadTexts:
    cgprsGtpGSNEchoFailedNotifCnt.setDescription(" The echo test failure count before the entry is deleted. ")
_CgprsGtpGgsnStats_ObjectIdentity = ObjectIdentity
cgprsGtpGgsnStats = _CgprsGtpGgsnStats_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 48, 1, 2, 2)
)
_CgprsGtpTotalNumAllocIpAddr_Type = Gauge32
_CgprsGtpTotalNumAllocIpAddr_Object = MibScalar
cgprsGtpTotalNumAllocIpAddr = _CgprsGtpTotalNumAllocIpAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 48, 1, 2, 2, 1),
    _CgprsGtpTotalNumAllocIpAddr_Type()
)
cgprsGtpTotalNumAllocIpAddr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgprsGtpTotalNumAllocIpAddr.setStatus("obsolete")
if mibBuilder.loadTexts:
    cgprsGtpTotalNumAllocIpAddr.setUnits("allocated dynamic addreses")
if mibBuilder.loadTexts:
    cgprsGtpTotalNumAllocIpAddr.setDescription("The current number of total allocated ip addresses on the GGSN.")
_CgprsGtpChargingMsgCnt_Type = Gauge32
_CgprsGtpChargingMsgCnt_Object = MibScalar
cgprsGtpChargingMsgCnt = _CgprsGtpChargingMsgCnt_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 48, 1, 2, 2, 2),
    _CgprsGtpChargingMsgCnt_Type()
)
cgprsGtpChargingMsgCnt.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgprsGtpChargingMsgCnt.setStatus("obsolete")
if mibBuilder.loadTexts:
    cgprsGtpChargingMsgCnt.setDescription("The current number of total charging messages in the queue. ")
_CgprsGtpNumAllocIpAddrTable_Object = MibTable
cgprsGtpNumAllocIpAddrTable = _CgprsGtpNumAllocIpAddrTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 48, 1, 2, 2, 3)
)
if mibBuilder.loadTexts:
    cgprsGtpNumAllocIpAddrTable.setStatus("obsolete")
if mibBuilder.loadTexts:
    cgprsGtpNumAllocIpAddrTable.setDescription("The table for currently allocated number of dynamic addreses , associated with a given APN.")
_CgprsGtpNumAllocIpAddrEntry_Object = MibTableRow
cgprsGtpNumAllocIpAddrEntry = _CgprsGtpNumAllocIpAddrEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 48, 1, 2, 2, 3, 1)
)
cgprsGtpNumAllocIpAddrEntry.setIndexNames(
    (0, "CISCO-GPRS-GTP-MIB", "cgprsGtpAPNId"),
)
if mibBuilder.loadTexts:
    cgprsGtpNumAllocIpAddrEntry.setStatus("obsolete")
if mibBuilder.loadTexts:
    cgprsGtpNumAllocIpAddrEntry.setDescription("The entry is created when a new APN is created. The entry is deleted when the associated APN is deleted. ")
_CgprsGtpNumAllocIpAddr_Type = Gauge32
_CgprsGtpNumAllocIpAddr_Object = MibTableColumn
cgprsGtpNumAllocIpAddr = _CgprsGtpNumAllocIpAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 48, 1, 2, 2, 3, 1, 1),
    _CgprsGtpNumAllocIpAddr_Type()
)
cgprsGtpNumAllocIpAddr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgprsGtpNumAllocIpAddr.setStatus("obsolete")
if mibBuilder.loadTexts:
    cgprsGtpNumAllocIpAddr.setDescription("Number of ip addresses allocated for the specified APN (as identified by cgprsGtpAPNId). ")
_CgprsGtpGgsnStatus_ObjectIdentity = ObjectIdentity
cgprsGtpGgsnStatus = _CgprsGtpGgsnStatus_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 48, 1, 2, 3)
)
_CgprsGtpVersion_Type = DisplayString
_CgprsGtpVersion_Object = MibScalar
cgprsGtpVersion = _CgprsGtpVersion_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 48, 1, 2, 3, 1),
    _CgprsGtpVersion_Type()
)
cgprsGtpVersion.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgprsGtpVersion.setStatus("obsolete")
if mibBuilder.loadTexts:
    cgprsGtpVersion.setDescription("The gtp version supported. ")
_CgprsGtpLastGSNidNoRespToEcho_Type = DisplayString
_CgprsGtpLastGSNidNoRespToEcho_Object = MibScalar
cgprsGtpLastGSNidNoRespToEcho = _CgprsGtpLastGSNidNoRespToEcho_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 48, 1, 2, 3, 2),
    _CgprsGtpLastGSNidNoRespToEcho_Type()
)
cgprsGtpLastGSNidNoRespToEcho.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgprsGtpLastGSNidNoRespToEcho.setStatus("obsolete")
if mibBuilder.loadTexts:
    cgprsGtpLastGSNidNoRespToEcho.setDescription("The name of the last peer GSN that does not reply to echo message. ")
_CgprsGtpLastGSNidRecovered_Type = DisplayString
_CgprsGtpLastGSNidRecovered_Object = MibScalar
cgprsGtpLastGSNidRecovered = _CgprsGtpLastGSNidRecovered_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 48, 1, 2, 3, 3),
    _CgprsGtpLastGSNidRecovered_Type()
)
cgprsGtpLastGSNidRecovered.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgprsGtpLastGSNidRecovered.setStatus("obsolete")
if mibBuilder.loadTexts:
    cgprsGtpLastGSNidRecovered.setDescription("The name of the last peer GSN that does not reply to echo message. ")
_CgprsGtpGSNidOfLastUnexpPDPCxt_Type = DisplayString
_CgprsGtpGSNidOfLastUnexpPDPCxt_Object = MibScalar
cgprsGtpGSNidOfLastUnexpPDPCxt = _CgprsGtpGSNidOfLastUnexpPDPCxt_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 48, 1, 2, 3, 4),
    _CgprsGtpGSNidOfLastUnexpPDPCxt_Type()
)
cgprsGtpGSNidOfLastUnexpPDPCxt.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgprsGtpGSNidOfLastUnexpPDPCxt.setStatus("obsolete")
if mibBuilder.loadTexts:
    cgprsGtpGSNidOfLastUnexpPDPCxt.setDescription("The name of the peer GSN whose PDP context is unexpected. ")
_CgprsGtpTIDOfLastUnexpPDPCxt_Type = DisplayString
_CgprsGtpTIDOfLastUnexpPDPCxt_Object = MibScalar
cgprsGtpTIDOfLastUnexpPDPCxt = _CgprsGtpTIDOfLastUnexpPDPCxt_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 48, 1, 2, 3, 5),
    _CgprsGtpTIDOfLastUnexpPDPCxt_Type()
)
cgprsGtpTIDOfLastUnexpPDPCxt.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgprsGtpTIDOfLastUnexpPDPCxt.setStatus("obsolete")
if mibBuilder.loadTexts:
    cgprsGtpTIDOfLastUnexpPDPCxt.setDescription("The TID of the last unexpected PDP Context activation. ")
_CgprsGtpRejReasonOfLastUnexpPDPCxt_Type = DisplayString
_CgprsGtpRejReasonOfLastUnexpPDPCxt_Object = MibScalar
cgprsGtpRejReasonOfLastUnexpPDPCxt = _CgprsGtpRejReasonOfLastUnexpPDPCxt_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 48, 1, 2, 3, 6),
    _CgprsGtpRejReasonOfLastUnexpPDPCxt_Type()
)
cgprsGtpRejReasonOfLastUnexpPDPCxt.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgprsGtpRejReasonOfLastUnexpPDPCxt.setStatus("obsolete")
if mibBuilder.loadTexts:
    cgprsGtpRejReasonOfLastUnexpPDPCxt.setDescription("The reason for rejecting the PDP Context activation. ")
_CiscoGprsGtpNotifPrefix_ObjectIdentity = ObjectIdentity
ciscoGprsGtpNotifPrefix = _CiscoGprsGtpNotifPrefix_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 48, 2)
)
_CiscoGprsGtpNotifs_ObjectIdentity = ObjectIdentity
ciscoGprsGtpNotifs = _CiscoGprsGtpNotifs_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 48, 2, 0)
)
_CiscoGprsGtpConformances_ObjectIdentity = ObjectIdentity
ciscoGprsGtpConformances = _CiscoGprsGtpConformances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 48, 3)
)
_CgprsGtpCompliances_ObjectIdentity = ObjectIdentity
cgprsGtpCompliances = _CgprsGtpCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 48, 3, 1)
)
_CgprsGtpGroups_ObjectIdentity = ObjectIdentity
cgprsGtpGroups = _CgprsGtpGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 48, 3, 2)
)

# Managed Objects groups

cgprsGtpGeneralConfigGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 48, 3, 2, 1)
)
cgprsGtpGeneralConfigGroup.setObjects(
      *(("CISCO-GPRS-GTP-MIB", "cgprsGtpT3TunnelTimer"),
        ("CISCO-GPRS-GTP-MIB", "cgprsGtpT3ResponseTimer"),
        ("CISCO-GPRS-GTP-MIB", "cgprsGtpN3Request"),
        ("CISCO-GPRS-GTP-MIB", "cgprsGtpN3BufferSize"),
        ("CISCO-GPRS-GTP-MIB", "cgprsGtpEchoRequestTimer"),
        ("CISCO-GPRS-GTP-MIB", "cgprsGtpGSNTotalBandwidthResrc"),
        ("CISCO-GPRS-GTP-MIB", "cgprsGtpMaxNumPDPCxts"),
        ("CISCO-GPRS-GTP-MIB", "cgprsGtpDroppedPktsMonTime"),
        ("CISCO-GPRS-GTP-MIB", "cgprsGtpNoRespToEchoNotifEnable"),
        ("CISCO-GPRS-GTP-MIB", "cgprsGtpPDPCxtActRejNotifEnable"))
)
if mibBuilder.loadTexts:
    cgprsGtpGeneralConfigGroup.setStatus("obsolete")
if mibBuilder.loadTexts:
    cgprsGtpGeneralConfigGroup.setDescription(" A collection of configurable GTP parameters for GGSN and SGSN. ")

cgprsGtpGgsnConfigGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 48, 3, 2, 2)
)
cgprsGtpGgsnConfigGroup.setObjects(
      *(("CISCO-GPRS-GTP-MIB", "cgprsGtpAPNAddrAllocMethodGlobDef"),
        ("CISCO-GPRS-GTP-MIB", "cgprsGtpChargingGWName"),
        ("CISCO-GPRS-GTP-MIB", "cgprsGtpChargingGWType"),
        ("CISCO-GPRS-GTP-MIB", "cgprsGtpChargingGWOperState"),
        ("CISCO-GPRS-GTP-MIB", "cgprsGtpChargingGWNotifEnable"),
        ("CISCO-GPRS-GTP-MIB", "cgprsGtpChargingGWRowStatus"),
        ("CISCO-GPRS-GTP-MIB", "cgprsGtpAPNName"),
        ("CISCO-GPRS-GTP-MIB", "cgprsGtpAPNAddrAllocMethod"),
        ("CISCO-GPRS-GTP-MIB", "cgprsGtpAPNRowStatus"))
)
if mibBuilder.loadTexts:
    cgprsGtpGgsnConfigGroup.setStatus("obsolete")
if mibBuilder.loadTexts:
    cgprsGtpGgsnConfigGroup.setDescription(" A collection of configurable GTP parameters on GGSN. ")

cgprsGtpGeneralStatsGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 48, 3, 2, 3)
)
cgprsGtpGeneralStatsGroup.setObjects(
      *(("CISCO-GPRS-GTP-MIB", "cgprsGtpCurRxPacketQueueSize"),
        ("CISCO-GPRS-GTP-MIB", "cgprsGtpCurActivatedPDPCxtsCnt"),
        ("CISCO-GPRS-GTP-MIB", "cgprsGtpCurUnexpRxGpduCnt"),
        ("CISCO-GPRS-GTP-MIB", "cgprsGtpCurRejPDPCxtActivationCnt"),
        ("CISCO-GPRS-GTP-MIB", "cgprsGtpTotalPktsDropped"),
        ("CISCO-GPRS-GTP-MIB", "cgprsGtpDroppedPktsTimeFrame"),
        ("CISCO-GPRS-GTP-MIB", "cgprsGtpDroppedPktsCnt"),
        ("CISCO-GPRS-GTP-MIB", "cgprsGtpCurMTForPremiumQos"),
        ("CISCO-GPRS-GTP-MIB", "cgprsGtpCurMTForNormalQos"),
        ("CISCO-GPRS-GTP-MIB", "cgprsGtpCurMTForBestEffortQos"),
        ("CISCO-GPRS-GTP-MIB", "cgprsGtpCurGSNBandwidthResrcUsed"),
        ("CISCO-GPRS-GTP-MIB", "cgprsGtpGSNEchoFailedNotifCnt"))
)
if mibBuilder.loadTexts:
    cgprsGtpGeneralStatsGroup.setStatus("obsolete")
if mibBuilder.loadTexts:
    cgprsGtpGeneralStatsGroup.setDescription(" A collection of stats for GTP on GGSN and SGSN. ")

cgprsGtpGgsnStatsGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 48, 3, 2, 4)
)
cgprsGtpGgsnStatsGroup.setObjects(
      *(("CISCO-GPRS-GTP-MIB", "cgprsGtpTotalNumAllocIpAddr"),
        ("CISCO-GPRS-GTP-MIB", "cgprsGtpChargingMsgCnt"))
)
if mibBuilder.loadTexts:
    cgprsGtpGgsnStatsGroup.setStatus("obsolete")
if mibBuilder.loadTexts:
    cgprsGtpGgsnStatsGroup.setDescription(" A collection of statistics for GTP on GGSN. ")

cgprsGtpGgsnStatusGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 48, 3, 2, 5)
)
cgprsGtpGgsnStatusGroup.setObjects(
      *(("CISCO-GPRS-GTP-MIB", "cgprsGtpVersion"),
        ("CISCO-GPRS-GTP-MIB", "cgprsGtpLastGSNidNoRespToEcho"),
        ("CISCO-GPRS-GTP-MIB", "cgprsGtpLastGSNidRecovered"),
        ("CISCO-GPRS-GTP-MIB", "cgprsGtpGSNidOfLastUnexpPDPCxt"),
        ("CISCO-GPRS-GTP-MIB", "cgprsGtpTIDOfLastUnexpPDPCxt"),
        ("CISCO-GPRS-GTP-MIB", "cgprsGtpRejReasonOfLastUnexpPDPCxt"),
        ("CISCO-GPRS-GTP-MIB", "cgprsGtpNumAllocIpAddr"))
)
if mibBuilder.loadTexts:
    cgprsGtpGgsnStatusGroup.setStatus("obsolete")
if mibBuilder.loadTexts:
    cgprsGtpGgsnStatusGroup.setDescription(" A collection of status for GTP on GGSN. ")


# Notification objects

cgprsGtpGSNPathFailedNotif = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 10, 48, 2, 0, 1)
)
cgprsGtpGSNPathFailedNotif.setObjects(
    ("CISCO-GPRS-GTP-MIB", "cgprsGtpLastGSNidNoRespToEcho")
)
if mibBuilder.loadTexts:
    cgprsGtpGSNPathFailedNotif.setStatus(
        "obsolete"
    )
if mibBuilder.loadTexts:
    cgprsGtpGSNPathFailedNotif.setDescription("The notification is sent when the GSN peer is failed to respond to the GTP 'Echo Request' message for cgprsGtpN3Request times and before the GSN entry is deleted from the GSN peer table.")

cgprsGtpGSNPathRecoveredNotif = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 10, 48, 2, 0, 2)
)
cgprsGtpGSNPathRecoveredNotif.setObjects(
    ("CISCO-GPRS-GTP-MIB", "cgprsGtpLastGSNidRecovered")
)
if mibBuilder.loadTexts:
    cgprsGtpGSNPathRecoveredNotif.setStatus(
        "obsolete"
    )
if mibBuilder.loadTexts:
    cgprsGtpGSNPathRecoveredNotif.setDescription("The notification is sent when the GSN peer is recovered from failure.")

cgprsGtpPDPCxtActivationRejNotif = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 10, 48, 2, 0, 3)
)
cgprsGtpPDPCxtActivationRejNotif.setObjects(
      *(("CISCO-GPRS-GTP-MIB", "cgprsGtpGSNidOfLastUnexpPDPCxt"),
        ("CISCO-GPRS-GTP-MIB", "cgprsGtpTIDOfLastUnexpPDPCxt"),
        ("CISCO-GPRS-GTP-MIB", "cgprsGtpRejReasonOfLastUnexpPDPCxt"))
)
if mibBuilder.loadTexts:
    cgprsGtpPDPCxtActivationRejNotif.setStatus(
        "obsolete"
    )
if mibBuilder.loadTexts:
    cgprsGtpPDPCxtActivationRejNotif.setDescription("This trap indicates that a PDP Context activation was rejected due to an overload, or some other abnormal condition. The trap indicates the Id of the GSN that rejected the PDP Context Activation, the IMSI Id of the MS, and the reson for rejection.")

cgprsGtpPrimaryChargingGWUpNotif = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 10, 48, 2, 0, 4)
)
if mibBuilder.loadTexts:
    cgprsGtpPrimaryChargingGWUpNotif.setStatus(
        "obsolete"
    )
if mibBuilder.loadTexts:
    cgprsGtpPrimaryChargingGWUpNotif.setDescription("This notification is sent when primary charging gateway is up. ")

cgprsGtpPrimaryChargingGWDownNotif = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 10, 48, 2, 0, 5)
)
if mibBuilder.loadTexts:
    cgprsGtpPrimaryChargingGWDownNotif.setStatus(
        "obsolete"
    )
if mibBuilder.loadTexts:
    cgprsGtpPrimaryChargingGWDownNotif.setDescription("This notification is sent when primary charging gateway is down. ")

cgprsGtpSecondaryChargingGWUpNotif = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 10, 48, 2, 0, 6)
)
if mibBuilder.loadTexts:
    cgprsGtpSecondaryChargingGWUpNotif.setStatus(
        "obsolete"
    )
if mibBuilder.loadTexts:
    cgprsGtpSecondaryChargingGWUpNotif.setDescription("This notification is sent when secondary charging gateway is up. ")

cgprsGtpSecondaryChargingGWDownNotif = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 10, 48, 2, 0, 7)
)
if mibBuilder.loadTexts:
    cgprsGtpSecondaryChargingGWDownNotif.setStatus(
        "obsolete"
    )
if mibBuilder.loadTexts:
    cgprsGtpSecondaryChargingGWDownNotif.setDescription("This notification is sent when secondary charging gateway is down. ")


# Notifications groups

cgprsGtpGgsnNotifGroup = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 48, 3, 2, 6)
)
cgprsGtpGgsnNotifGroup.setObjects(
      *(("CISCO-GPRS-GTP-MIB", "cgprsGtpGSNPathFailedNotif"),
        ("CISCO-GPRS-GTP-MIB", "cgprsGtpGSNPathRecoveredNotif"),
        ("CISCO-GPRS-GTP-MIB", "cgprsGtpPDPCxtActivationRejNotif"),
        ("CISCO-GPRS-GTP-MIB", "cgprsGtpPrimaryChargingGWUpNotif"),
        ("CISCO-GPRS-GTP-MIB", "cgprsGtpPrimaryChargingGWDownNotif"),
        ("CISCO-GPRS-GTP-MIB", "cgprsGtpSecondaryChargingGWUpNotif"),
        ("CISCO-GPRS-GTP-MIB", "cgprsGtpSecondaryChargingGWDownNotif"))
)
if mibBuilder.loadTexts:
    cgprsGtpGgsnNotifGroup.setStatus(
        "obsolete"
    )
if mibBuilder.loadTexts:
    cgprsGtpGgsnNotifGroup.setDescription(" A collection of notifications on GGSN.")


# Agent capabilities


# Module compliance

cgprsGtpCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 10, 48, 3, 1, 1)
)
cgprsGtpCompliance.setObjects(
      *(("CISCO-GPRS-GTP-MIB", "cgprsGtpGeneralConfigGroup"),
        ("CISCO-GPRS-GTP-MIB", "cgprsGtpGeneralStatsGroup"),
        ("CISCO-GPRS-GTP-MIB", "cgprsGtpGgsnConfigGroup"),
        ("CISCO-GPRS-GTP-MIB", "cgprsGtpGgsnStatsGroup"),
        ("CISCO-GPRS-GTP-MIB", "cgprsGtpGgsnStatusGroup"))
)
if mibBuilder.loadTexts:
    cgprsGtpCompliance.setStatus(
        "obsolete"
    )
if mibBuilder.loadTexts:
    cgprsGtpCompliance.setDescription(" The compliance statement for entities which implement the CISCO GPRS GTP MIB. ")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-GPRS-GTP-MIB",
    **{"ciscoGprsGtpMIB": ciscoGprsGtpMIB,
       "ciscoGprsGtpMIBObjects": ciscoGprsGtpMIBObjects,
       "ciscoGprsGtpConfig": ciscoGprsGtpConfig,
       "cgprsGtpGeneralConfig": cgprsGtpGeneralConfig,
       "cgprsGtpT3TunnelTimer": cgprsGtpT3TunnelTimer,
       "cgprsGtpT3ResponseTimer": cgprsGtpT3ResponseTimer,
       "cgprsGtpN3Request": cgprsGtpN3Request,
       "cgprsGtpN3BufferSize": cgprsGtpN3BufferSize,
       "cgprsGtpEchoRequestTimer": cgprsGtpEchoRequestTimer,
       "cgprsGtpGSNTotalBandwidthResrc": cgprsGtpGSNTotalBandwidthResrc,
       "cgprsGtpMaxNumPDPCxts": cgprsGtpMaxNumPDPCxts,
       "cgprsGtpDroppedPktsMonTime": cgprsGtpDroppedPktsMonTime,
       "cgprsGtpNoRespToEchoNotifEnable": cgprsGtpNoRespToEchoNotifEnable,
       "cgprsGtpPDPCxtActRejNotifEnable": cgprsGtpPDPCxtActRejNotifEnable,
       "cgprsGtpGgsnConfig": cgprsGtpGgsnConfig,
       "cgprsGtpAPNAddrAllocMethodGlobDef": cgprsGtpAPNAddrAllocMethodGlobDef,
       "cgprsGtpChargingGWTable": cgprsGtpChargingGWTable,
       "cgprsGtpChargingGWEntry": cgprsGtpChargingGWEntry,
       "cgprsGtpChargingGWid": cgprsGtpChargingGWid,
       "cgprsGtpChargingGWName": cgprsGtpChargingGWName,
       "cgprsGtpChargingGWType": cgprsGtpChargingGWType,
       "cgprsGtpChargingGWOperState": cgprsGtpChargingGWOperState,
       "cgprsGtpChargingGWNotifEnable": cgprsGtpChargingGWNotifEnable,
       "cgprsGtpChargingGWRowStatus": cgprsGtpChargingGWRowStatus,
       "cgprsGtpAPNTable": cgprsGtpAPNTable,
       "cgprsGtpAPNEntry": cgprsGtpAPNEntry,
       "cgprsGtpAPNId": cgprsGtpAPNId,
       "cgprsGtpAPNName": cgprsGtpAPNName,
       "cgprsGtpAPNAddrAllocMethod": cgprsGtpAPNAddrAllocMethod,
       "cgprsGtpAPNRowStatus": cgprsGtpAPNRowStatus,
       "ciscoGprsGtpStats": ciscoGprsGtpStats,
       "cgprsGtpGeneralStats": cgprsGtpGeneralStats,
       "cgprsGtpCurRxPacketQueueSize": cgprsGtpCurRxPacketQueueSize,
       "cgprsGtpCurActivatedPDPCxtsCnt": cgprsGtpCurActivatedPDPCxtsCnt,
       "cgprsGtpCurUnexpRxGpduCnt": cgprsGtpCurUnexpRxGpduCnt,
       "cgprsGtpCurRejPDPCxtActivationCnt": cgprsGtpCurRejPDPCxtActivationCnt,
       "cgprsGtpTotalPktsDropped": cgprsGtpTotalPktsDropped,
       "cgprsGtpDroppedPktsTimeFrame": cgprsGtpDroppedPktsTimeFrame,
       "cgprsGtpDroppedPktsCnt": cgprsGtpDroppedPktsCnt,
       "cgprsGtpCurMTForPremiumQos": cgprsGtpCurMTForPremiumQos,
       "cgprsGtpCurMTForNormalQos": cgprsGtpCurMTForNormalQos,
       "cgprsGtpCurMTForBestEffortQos": cgprsGtpCurMTForBestEffortQos,
       "cgprsGtpCurGSNBandwidthResrcUsed": cgprsGtpCurGSNBandwidthResrcUsed,
       "cgprsGtpGSNTable": cgprsGtpGSNTable,
       "cgprsGtpGSNEntry": cgprsGtpGSNEntry,
       "cgprsGtpGSNid": cgprsGtpGSNid,
       "cgprsGtpGSNEchoFailedNotifCnt": cgprsGtpGSNEchoFailedNotifCnt,
       "cgprsGtpGgsnStats": cgprsGtpGgsnStats,
       "cgprsGtpTotalNumAllocIpAddr": cgprsGtpTotalNumAllocIpAddr,
       "cgprsGtpChargingMsgCnt": cgprsGtpChargingMsgCnt,
       "cgprsGtpNumAllocIpAddrTable": cgprsGtpNumAllocIpAddrTable,
       "cgprsGtpNumAllocIpAddrEntry": cgprsGtpNumAllocIpAddrEntry,
       "cgprsGtpNumAllocIpAddr": cgprsGtpNumAllocIpAddr,
       "cgprsGtpGgsnStatus": cgprsGtpGgsnStatus,
       "cgprsGtpVersion": cgprsGtpVersion,
       "cgprsGtpLastGSNidNoRespToEcho": cgprsGtpLastGSNidNoRespToEcho,
       "cgprsGtpLastGSNidRecovered": cgprsGtpLastGSNidRecovered,
       "cgprsGtpGSNidOfLastUnexpPDPCxt": cgprsGtpGSNidOfLastUnexpPDPCxt,
       "cgprsGtpTIDOfLastUnexpPDPCxt": cgprsGtpTIDOfLastUnexpPDPCxt,
       "cgprsGtpRejReasonOfLastUnexpPDPCxt": cgprsGtpRejReasonOfLastUnexpPDPCxt,
       "ciscoGprsGtpNotifPrefix": ciscoGprsGtpNotifPrefix,
       "ciscoGprsGtpNotifs": ciscoGprsGtpNotifs,
       "cgprsGtpGSNPathFailedNotif": cgprsGtpGSNPathFailedNotif,
       "cgprsGtpGSNPathRecoveredNotif": cgprsGtpGSNPathRecoveredNotif,
       "cgprsGtpPDPCxtActivationRejNotif": cgprsGtpPDPCxtActivationRejNotif,
       "cgprsGtpPrimaryChargingGWUpNotif": cgprsGtpPrimaryChargingGWUpNotif,
       "cgprsGtpPrimaryChargingGWDownNotif": cgprsGtpPrimaryChargingGWDownNotif,
       "cgprsGtpSecondaryChargingGWUpNotif": cgprsGtpSecondaryChargingGWUpNotif,
       "cgprsGtpSecondaryChargingGWDownNotif": cgprsGtpSecondaryChargingGWDownNotif,
       "ciscoGprsGtpConformances": ciscoGprsGtpConformances,
       "cgprsGtpCompliances": cgprsGtpCompliances,
       "cgprsGtpCompliance": cgprsGtpCompliance,
       "cgprsGtpGroups": cgprsGtpGroups,
       "cgprsGtpGeneralConfigGroup": cgprsGtpGeneralConfigGroup,
       "cgprsGtpGgsnConfigGroup": cgprsGtpGgsnConfigGroup,
       "cgprsGtpGeneralStatsGroup": cgprsGtpGeneralStatsGroup,
       "cgprsGtpGgsnStatsGroup": cgprsGtpGgsnStatsGroup,
       "cgprsGtpGgsnStatusGroup": cgprsGtpGgsnStatusGroup,
       "cgprsGtpGgsnNotifGroup": cgprsGtpGgsnNotifGroup}
)
