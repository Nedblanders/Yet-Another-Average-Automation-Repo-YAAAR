# SNMP MIB module (CISCO-METRO-PHY-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-METRO-PHY-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:50:16 2026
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

(ifIndex,) = mibBuilder.importSymbols(
    "IF-MIB",
    "ifIndex")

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
 TextualConvention,
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "TextualConvention",
    "TruthValue")


# MODULE-IDENTITY

ciscoMetroPhyMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 69)
)
if mibBuilder.loadTexts:
    ciscoMetroPhyMIB.setRevisions(
        ("2005-09-02 00:00",
         "2004-11-19 00:00",
         "2003-08-25 00:00",
         "2003-01-08 00:00",
         "2002-05-14 00:00",
         "2001-08-31 00:00",
         "2001-04-19 00:00")
    )
if mibBuilder.loadTexts:
    ciscoMetroPhyMIB.setLastUpdated("200509020000Z")
if mibBuilder.loadTexts:
    ciscoMetroPhyMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoMetroPhyMIB.setContactInfo("Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 Tel: +1 800 553-NETS E-mail: cs-dwdm@cisco.com")
if mibBuilder.loadTexts:
    ciscoMetroPhyMIB.setDescription("This MIB module defines the managed objects for physical layer related interface configurations and objects for the protocol specific error counters for DWDM optical switches. This MIB contains three groups. The first group, cmPhyIf group, handles the physical layer related interface configurations. The cmPhyIfTable has objects for configuring protocol, rate, error monitoring, loopback mode and safety features like OFC (Open Fibre Control), laser safety control and forward laser control. The second group, cmPhyStatistics group, represents the counters that collect error statistics on the received data traffic for all protocols except SONET. The error statistics for SONET are covered in the SONET-MIB. The third group, cmPhySonetSectionTrace group, provides objects for section trace monitoring on SONET/SDH interfaces. ")


# Types definitions


# TEXTUAL-CONVENTIONS



class TransmissionType(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("unknown", 1),
          ("copper", 2),
          ("optical", 3))
    )

    if mibBuilder.loadTexts:
        description = "An integer value that identifies the physical layer medium used across an interface. The value 'unknown' indicates the physical layer medium is not known. The value 'copper' indicates the physical layer medium is copper. The value 'optical' indicates the physical layer medium is optical."


class ProtocolType(TextualConvention, Integer32):
    status = "current"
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
              13,
              14,
              15,
              16,
              17,
              18,
              19,
              20,
              21,
              22)
        )
    )
    namedValues = NamedValues(
        *(("other", 1),
          ("unknown", 2),
          ("gigabitEthernet", 3),
          ("tenGigabitEthernet", 4),
          ("fibreChannel", 5),
          ("ficon", 6),
          ("escon", 7),
          ("sonet", 8),
          ("sdh", 9),
          ("sysplexIscCompatibility", 10),
          ("sysplexIscPeer", 11),
          ("sysplexTimerEtr", 12),
          ("sysplexTimerClo", 13),
          ("fastEthernet", 14),
          ("fddi", 15),
          ("e1", 16),
          ("t1", 17),
          ("e3", 18),
          ("t3", 19),
          ("dvb", 20),
          ("sdi", 21),
          ("its", 22))
    )

    if mibBuilder.loadTexts:
        description = "An integer value that identifies the protocol used across an interface. The value 'e1' indicates an interface that implements the physical layer of E1. The value 't1' indicates an interface that implements the physical layer of T1. The value 'e3' indicates an interface that implements the physical layer of E3. The value 't3' indicates an interface that implements the physical layer of T3. The value 'dvb' indicates an interface that implements the physical layer of DVB. The value 'sdi' indicates an interface that implements the physical layer of SDI. The value 'its' indicates an interface that implements the physical layer of ITS. "


class TriValue(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("true", 1),
          ("false", 2),
          ("notApplicable", 3))
    )

    if mibBuilder.loadTexts:
        description = "A three codepoint value."


class CmRateType(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4,
              5,
              6)
        )
    )
    namedValues = NamedValues(
        *(("unknown", 1),
          ("auto", 2),
          ("oneGbps", 3),
          ("twoGbps", 4),
          ("fourGbps", 5),
          ("tenGbps", 6))
    )

    if mibBuilder.loadTexts:
        description = "An integer value that identifies the rate of the interface. The value 'unknown' indicates the rate of the interface is not known. The value 'auto' indicates the rate of the interface is auto. The client interface will automatically negotiates its speed with its peer. The value 'oneGbps' indicates the rate of the interface is 1 Gigabits/sec. The value 'twoGbps' indicates the rate of the interface is 2 Gigabits/sec. The value 'fourGbps' indicates the rate of the interface is 4 Gigabits/sec. The value 'tenGbps' indicates the rate of the interface is 10 Gigabits/sec."


class CmNegotiatedRateType(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4,
              5,
              6)
        )
    )
    namedValues = NamedValues(
        *(("notApplicable", 1),
          ("negotiating", 2),
          ("oneGbps", 3),
          ("twoGbps", 4),
          ("fourGbps", 5),
          ("tenGbps", 6))
    )

    if mibBuilder.loadTexts:
        description = "An integer value that identifies the current rate of the interface after the auto negotiation. The value 'notApplicable' indicates this object is not applicable for the interface. The value 'negotiating' indicates the interface is in the process of negotiating its speed with its peer. The value 'oneGbps' indicates the rate of the interface is 1 Gigabits/sec after auto negotiation. The value 'twoGbps' indicates the rate of the interface is 2 Gigabits/sec after auto negotiation. The value 'fourGbps' indicates the rate of the interface is 4 Gigabits/sec after auto negotiation. The value 'tenGbps' indicates the rate of the interface is 10 Gigabits/sec after auto negotiation."


# MIB Managed Objects in the order of their OIDs

_CiscoMetroPhyMIBObjects_ObjectIdentity = ObjectIdentity
ciscoMetroPhyMIBObjects = _CiscoMetroPhyMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 69, 1)
)
_CmPhyIf_ObjectIdentity = ObjectIdentity
cmPhyIf = _CmPhyIf_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 69, 1, 1)
)
_CmPhyIfTable_Object = MibTable
cmPhyIfTable = _CmPhyIfTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 69, 1, 1, 1)
)
if mibBuilder.loadTexts:
    cmPhyIfTable.setStatus("current")
if mibBuilder.loadTexts:
    cmPhyIfTable.setDescription("This table allows physical layer related interface configurations on an interface.")
_CmPhyIfEntry_Object = MibTableRow
cmPhyIfEntry = _CmPhyIfEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 69, 1, 1, 1, 1)
)
cmPhyIfEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    cmPhyIfEntry.setStatus("current")
if mibBuilder.loadTexts:
    cmPhyIfEntry.setDescription("A collection of objects for configuration on an interface.")


class _CmPhyIfMode_Type(Integer32):
    """Custom type cmPhyIfMode based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("mode2R", 1),
          ("mode3R", 2))
    )


_CmPhyIfMode_Type.__name__ = "Integer32"
_CmPhyIfMode_Object = MibTableColumn
cmPhyIfMode = _CmPhyIfMode_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 69, 1, 1, 1, 1, 1),
    _CmPhyIfMode_Type()
)
cmPhyIfMode.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cmPhyIfMode.setStatus("current")
if mibBuilder.loadTexts:
    cmPhyIfMode.setDescription("This object allows the management client to configure the mode of operation for the client interface modules. When in 2R mode, there is no protocol type, clock rate or monitoring to be configured i.e. the next three objects would be read-only. When in 3R mode, monitoring can be enabled or disabled and the clock rate and protocol should be configured.")
_CmPhyIfProtocol_Type = ProtocolType
_CmPhyIfProtocol_Object = MibTableColumn
cmPhyIfProtocol = _CmPhyIfProtocol_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 69, 1, 1, 1, 1, 2),
    _CmPhyIfProtocol_Type()
)
cmPhyIfProtocol.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cmPhyIfProtocol.setStatus("current")
if mibBuilder.loadTexts:
    cmPhyIfProtocol.setDescription("This object is used to specify the protocol of the data carried over the client side interface. This object applies to linecards which support a variety of protocols and allow dynamic configuration of the specific protocol to be monitored on the interface. The ifType value for such interfaces remains fixed. The agent may use this object to identify the protocol to be monitored (see the cmPhyIfMonitor object), to set the clock rate for the interface (see the cmPhyIfClockRate object), or to enable or disable functionality related to the protocol, for example OFC (see the cmPhyIfOFC object). The value of this object cannot be modified when the cmPhyIfMonitor object is set to 'true' for that interface. Also, this object does not apply to the trunk side interfaces.")


class _CmPhyIfClockRate_Type(Integer32):
    """Custom type cmPhyIfClockRate based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 10312000),
    )


_CmPhyIfClockRate_Type.__name__ = "Integer32"
_CmPhyIfClockRate_Object = MibTableColumn
cmPhyIfClockRate = _CmPhyIfClockRate_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 69, 1, 1, 1, 1, 3),
    _CmPhyIfClockRate_Type()
)
cmPhyIfClockRate.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cmPhyIfClockRate.setStatus("current")
if mibBuilder.loadTexts:
    cmPhyIfClockRate.setUnits("kHz")
if mibBuilder.loadTexts:
    cmPhyIfClockRate.setDescription("This object allows the management client to set the clock rate across the client side interface. Due to hardware limitations, all values may not be supported. The default value of this object depends on the value of the cmPhyIfProtocol object. When the value of the cmPhyIfProtocol object is reset, the value of this object will be automatically set to the default for that protocol. In case of protocols that support multiple rates, the default value of this object will be the lowest rate possible for that protocol. For example, if the value of cmPhyIfProtocol is set to 'sonet', the default value of cmPhyIfClockRate is set to the OC-3 rate of 155520 kHz. If a non-default value is desired, then this object must be set after the cmPhyIfProtocol object has been reset. This object must be set to a supported clock rate when setting cmPhyIfProtocol to 'unknown'. In 2R mode of operation, this object is not applicable and will have a default value of 0. The value of this object cannot be modified when the cmPhyIfMonitor object is set to 'true' for that interface. Also, this object is not applicable to trunk side interfaces.")
_CmPhyIfMonitor_Type = TruthValue
_CmPhyIfMonitor_Object = MibTableColumn
cmPhyIfMonitor = _CmPhyIfMonitor_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 69, 1, 1, 1, 1, 4),
    _CmPhyIfMonitor_Type()
)
cmPhyIfMonitor.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cmPhyIfMonitor.setStatus("current")
if mibBuilder.loadTexts:
    cmPhyIfMonitor.setDescription("This object allows the management client to enable monitoring of the error counters on an interface, by writing a value of 'true' to this object. To bypass the monitoring hardware, a value of 'false' must be written to this object. Monitoring does not apply when the value of cmPhyIfProtocol is 'unknown'.")


class _CmPhyIfLoopback_Type(Integer32):
    """Custom type cmPhyIfLoopback based on Integer32"""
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
        *(("noLoop", 1),
          ("diagnosticLoop", 2),
          ("lineLoop", 3),
          ("otherLoop", 4))
    )


_CmPhyIfLoopback_Type.__name__ = "Integer32"
_CmPhyIfLoopback_Object = MibTableColumn
cmPhyIfLoopback = _CmPhyIfLoopback_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 69, 1, 1, 1, 1, 5),
    _CmPhyIfLoopback_Type()
)
cmPhyIfLoopback.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cmPhyIfLoopback.setStatus("current")
if mibBuilder.loadTexts:
    cmPhyIfLoopback.setDescription("This object allows the management client to configure loopback for the client side or trunk side interfaces. 'noLoop' - No Loopback present. 'diagnosticLoop' - This is an internal loopback, where the data stream is looped from the transmit to receive section. It is used for hardware debug, bring-up and diagnostics. 'lineLoop' - In this mode, the receive data stream is looped back to the transmit side. 'otherLoop' - This indicates loopbacks not defined here. The default value of this object will be 'noLoop'.")
_CmPhyIfOFC_Type = TruthValue
_CmPhyIfOFC_Object = MibTableColumn
cmPhyIfOFC = _CmPhyIfOFC_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 69, 1, 1, 1, 1, 6),
    _CmPhyIfOFC_Type()
)
cmPhyIfOFC.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cmPhyIfOFC.setStatus("current")
if mibBuilder.loadTexts:
    cmPhyIfOFC.setDescription("This object allows the management client to enable OFC(Open Fibre Control) safety protocol for the client side interfaces, by writing a 'true' value to this object. A 'false' value would disable OFC. The default value of this object varies depending on the value of cmPhyIfProtocol and cmPhyIfClockRate. When cmPhyIfProtocol or cmPhyIfClockRate is reset, then the value of this object is automatically reset to the default value for that protocol or rate. If non-default OFC behavior is desired, then this object should be set after cmPhyIfProtocol or cmPhyIfClockRate has been reset. This object is not applicable to trunk side interfaces.")
_CmPhyIfLaserSafetyControl_Type = TruthValue
_CmPhyIfLaserSafetyControl_Object = MibTableColumn
cmPhyIfLaserSafetyControl = _CmPhyIfLaserSafetyControl_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 69, 1, 1, 1, 1, 7),
    _CmPhyIfLaserSafetyControl_Type()
)
cmPhyIfLaserSafetyControl.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cmPhyIfLaserSafetyControl.setStatus("deprecated")
if mibBuilder.loadTexts:
    cmPhyIfLaserSafetyControl.setDescription("This object allows the management client to enable laser safety control feature on the trunk side interfaces by writing a true value to this object. If laser safety control is enabled, the transmit laser on the trunk side is shut when the receive signal is not available on the fiber. A 'false' value disables this feature and is the default value assigned to this object. Laser safety control would not apply in case of splitter protection on the optical switch.")
_CmPhyIfForwardLaserControl_Type = TruthValue
_CmPhyIfForwardLaserControl_Object = MibTableColumn
cmPhyIfForwardLaserControl = _CmPhyIfForwardLaserControl_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 69, 1, 1, 1, 1, 8),
    _CmPhyIfForwardLaserControl_Type()
)
cmPhyIfForwardLaserControl.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cmPhyIfForwardLaserControl.setStatus("deprecated")
if mibBuilder.loadTexts:
    cmPhyIfForwardLaserControl.setDescription("This object allows the management client to enable forward laser control on the client or trunk side interfaces by writing a true value to this object. If forward laser control is enabled, the transmit laser is shut when the cross-connect receive port on the switch is in alarm condition. A 'false' value disables this feature and is the default value assigned to this object.")


class _CmPhyIfTxBufferSize_Type(Unsigned32):
    """Custom type cmPhyIfTxBufferSize based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65536),
    )


_CmPhyIfTxBufferSize_Type.__name__ = "Unsigned32"
_CmPhyIfTxBufferSize_Object = MibTableColumn
cmPhyIfTxBufferSize = _CmPhyIfTxBufferSize_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 69, 1, 1, 1, 1, 9),
    _CmPhyIfTxBufferSize_Type()
)
cmPhyIfTxBufferSize.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cmPhyIfTxBufferSize.setStatus("current")
if mibBuilder.loadTexts:
    cmPhyIfTxBufferSize.setUnits("bytes")
if mibBuilder.loadTexts:
    cmPhyIfTxBufferSize.setDescription("This object applies when circuit emulation of the client protocol is used. It allows the management client to configure the size of the transmit buffer on the client port. A value of 0 implies that this object does not apply to this interface. Controlling the size of the transmit buffer on a client port may be essential in scenarios where packet streams from various client ports are aggregated onto a single trunk port. The latency associated with an elementary stream received on a client port, from the trunk port is influenced by the nature of other elementary streams in the aggregate. For example, a giant packet in one stream will increase latency in processing packets in other elementary streams. The size of the transmit buffer on the client port must be configured proportional to this expected latency. Increasing the buffer size when latency is higher helps in reassembly of fragmented packets before transmitting them to the client device. Note that increasing the buffer size results in higher latency even when the elementary packet stream is not subject to high jitters. Refer to the platform specific documentation for guidelines on configuring this buffer size.")
_CmPhyIfAutoNegotiation_Type = TriValue
_CmPhyIfAutoNegotiation_Object = MibTableColumn
cmPhyIfAutoNegotiation = _CmPhyIfAutoNegotiation_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 69, 1, 1, 1, 1, 10),
    _CmPhyIfAutoNegotiation_Type()
)
cmPhyIfAutoNegotiation.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cmPhyIfAutoNegotiation.setStatus("current")
if mibBuilder.loadTexts:
    cmPhyIfAutoNegotiation.setDescription("This object allows the management client to enable auto negotiation signaling on the client side interface, by writing a 'true' value to this object. A 'false' value would disable auto negotiation. Setting the value 'notApplicable' to this object will not change the existing value in this object. Auto negotiation is applicable only for a few client protocols such as gigabitEthernet. If the client interface does not support 'auto negotiation' feature, then this object has the value of 'notApplicable' and the value will not be changed via a set operation.")
_CmPhyIfTransType_Type = TransmissionType
_CmPhyIfTransType_Object = MibTableColumn
cmPhyIfTransType = _CmPhyIfTransType_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 69, 1, 1, 1, 1, 11),
    _CmPhyIfTransType_Type()
)
cmPhyIfTransType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmPhyIfTransType.setStatus("current")
if mibBuilder.loadTexts:
    cmPhyIfTransType.setDescription("This object is used to identify the physical layer medium used for carrying data. For non-relevant interfaces, this value is 'unknown'.")
_CmPhyIfRate_Type = CmRateType
_CmPhyIfRate_Object = MibTableColumn
cmPhyIfRate = _CmPhyIfRate_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 69, 1, 1, 1, 1, 12),
    _CmPhyIfRate_Type()
)
cmPhyIfRate.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cmPhyIfRate.setStatus("current")
if mibBuilder.loadTexts:
    cmPhyIfRate.setDescription("This object is used to specify the rate of the interface. The value of 'unknown' implies that this object does not apply to this interface.")
_CmPhyIfNegotiatedRate_Type = CmNegotiatedRateType
_CmPhyIfNegotiatedRate_Object = MibTableColumn
cmPhyIfNegotiatedRate = _CmPhyIfNegotiatedRate_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 69, 1, 1, 1, 1, 13),
    _CmPhyIfNegotiatedRate_Type()
)
cmPhyIfNegotiatedRate.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmPhyIfNegotiatedRate.setStatus("current")
if mibBuilder.loadTexts:
    cmPhyIfNegotiatedRate.setDescription("This object is used to identify the current rate of the interface after the auto negotation. This object is valid only if the object cmPhyIfRate is configured as 'auto'.")


class _CmPhyIfOverSubscription_Type(TriValue):
    """Custom type cmPhyIfOverSubscription based on TriValue"""
    defaultValue = 2


_CmPhyIfOverSubscription_Type.__name__ = "TriValue"
_CmPhyIfOverSubscription_Object = MibTableColumn
cmPhyIfOverSubscription = _CmPhyIfOverSubscription_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 69, 1, 1, 1, 1, 14),
    _CmPhyIfOverSubscription_Type()
)
cmPhyIfOverSubscription.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cmPhyIfOverSubscription.setStatus("current")
if mibBuilder.loadTexts:
    cmPhyIfOverSubscription.setDescription("Oversubscription allows the user to carry multiple clients over the trunk to efficiently utilize the trunk bandwidth. This object allows the management client to enable over subscription on an interface by setting a value of 'true' to this object. A 'false' value would disable over subscription. Setting the value 'notApplicable' to this object is not allowed. The value of 'notApplicable' implies that this object does not apply to this interface.")


class _CmPhyIfClientSubrate_Type(Unsigned32):
    """Custom type cmPhyIfClientSubrate based on Unsigned32"""
    defaultValue = 0

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4240),
    )


_CmPhyIfClientSubrate_Type.__name__ = "Unsigned32"
_CmPhyIfClientSubrate_Object = MibTableColumn
cmPhyIfClientSubrate = _CmPhyIfClientSubrate_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 69, 1, 1, 1, 1, 15),
    _CmPhyIfClientSubrate_Type()
)
cmPhyIfClientSubrate.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cmPhyIfClientSubrate.setStatus("current")
if mibBuilder.loadTexts:
    cmPhyIfClientSubrate.setUnits("mega-bytes-per-second")
if mibBuilder.loadTexts:
    cmPhyIfClientSubrate.setDescription("This object allows the management client to specify the subrate bandwidth of the oversubscribed trunk which carries this client. A value of 0 implies that this object does not apply to this interface.")


class _CmPhyIfClientSubrateLock_Type(TruthValue):
    """Custom type cmPhyIfClientSubrateLock based on TruthValue"""
    defaultValue = 2


_CmPhyIfClientSubrateLock_Type.__name__ = "TruthValue"
_CmPhyIfClientSubrateLock_Object = MibTableColumn
cmPhyIfClientSubrateLock = _CmPhyIfClientSubrateLock_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 69, 1, 1, 1, 1, 16),
    _CmPhyIfClientSubrateLock_Type()
)
cmPhyIfClientSubrateLock.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cmPhyIfClientSubrateLock.setStatus("current")
if mibBuilder.loadTexts:
    cmPhyIfClientSubrateLock.setDescription("This object allows the management client to lock the subrate bandwidth on an interface, by writing a value of 'true' to this object. A 'false' value would disable the bandwidth lock. If the clients bandwidth is locked then this client will not share its bandwidth with the other clients on the same oversubscribed trunk. SubrateLock does not apply when the value of cmPhyIfClientSubrate is zero.")
_CmPhyStatistics_ObjectIdentity = ObjectIdentity
cmPhyStatistics = _CmPhyStatistics_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 69, 1, 2)
)
_CmPhyStatisticsTable_Object = MibTable
cmPhyStatisticsTable = _CmPhyStatisticsTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 69, 1, 2, 1)
)
if mibBuilder.loadTexts:
    cmPhyStatisticsTable.setStatus("current")
if mibBuilder.loadTexts:
    cmPhyStatisticsTable.setDescription("This table contains the cumulative error statistics being collected for the different medium types, except SONET, on the client side and an object for the optical power level on the trunk side. The error statistics for SONET are covered by the sonetSectionCurrentTable and the sonetSectionIntervalTable in the RFC1595-MIB.")
_CmPhyStatisticsEntry_Object = MibTableRow
cmPhyStatisticsEntry = _CmPhyStatisticsEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 69, 1, 2, 1, 1)
)
cmPhyStatisticsEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    cmPhyStatisticsEntry.setStatus("current")
if mibBuilder.loadTexts:
    cmPhyStatisticsEntry.setDescription("An entry in the cmPhyStatisticsTable.")


class _CmPhyRxPower_Type(Integer32):
    """Custom type cmPhyRxPower based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(-4000, 0),
    )


_CmPhyRxPower_Type.__name__ = "Integer32"
_CmPhyRxPower_Object = MibTableColumn
cmPhyRxPower = _CmPhyRxPower_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 69, 1, 2, 1, 1, 1),
    _CmPhyRxPower_Type()
)
cmPhyRxPower.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmPhyRxPower.setStatus("deprecated")
if mibBuilder.loadTexts:
    cmPhyRxPower.setUnits("dBm")
if mibBuilder.loadTexts:
    cmPhyRxPower.setDescription("This object gives the optical power level received on the trunk side interface. The actual value of the power level received on the interface is the value of this object divided by 100. This object is not applicable to client side interfaces. This object has been deprecated since a similar object has been defined in the CISCO-OPTICAL-MONITOR-MIB.")
_CmPhyRxCVRD_Type = Counter32
_CmPhyRxCVRD_Object = MibTableColumn
cmPhyRxCVRD = _CmPhyRxCVRD_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 69, 1, 2, 1, 1, 2),
    _CmPhyRxCVRD_Type()
)
cmPhyRxCVRD.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmPhyRxCVRD.setStatus("current")
if mibBuilder.loadTexts:
    cmPhyRxCVRD.setDescription("This object represents the lower word value of the counter associated with the number of code violations and running disparity errors encountered, in the receive direction. NOTE: The object cmPhyRxCVRDOverflow contains the higher 32 bits of this counter value. SNMP v2c or v3 managers can use the cmPhyHCRxCVRD object directly which is a 64 bit counter.")
_CmPhyRxCVRDOverflow_Type = Counter32
_CmPhyRxCVRDOverflow_Object = MibTableColumn
cmPhyRxCVRDOverflow = _CmPhyRxCVRDOverflow_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 69, 1, 2, 1, 1, 3),
    _CmPhyRxCVRDOverflow_Type()
)
cmPhyRxCVRDOverflow.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmPhyRxCVRDOverflow.setStatus("current")
if mibBuilder.loadTexts:
    cmPhyRxCVRDOverflow.setDescription("This object represents the high word value of the counter associated with the number of code violations and running disparity errors encountered, in the receive direction. NOTE: The object cmPhyRxCVRD contains the lower 32 bits of this counter value. If the error count is greater than 4,294,967,295 the higher word value will be stored in this object. SNMP v2c or v3 managers can use the cmPhyHCRxCVRD object directly which is a 64 bit counter.")
_CmPhyHCRxCVRD_Type = Counter64
_CmPhyHCRxCVRD_Object = MibTableColumn
cmPhyHCRxCVRD = _CmPhyHCRxCVRD_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 69, 1, 2, 1, 1, 4),
    _CmPhyHCRxCVRD_Type()
)
cmPhyHCRxCVRD.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmPhyHCRxCVRD.setStatus("current")
if mibBuilder.loadTexts:
    cmPhyHCRxCVRD.setDescription("This object represents the counter associated with the number of code violations and running disparity errors encountered, in the receive direction. This is a High Capacity (64 bit) version of the cmPhyRxCVRD counter.")
_CmPhyRxHEC_Type = Counter32
_CmPhyRxHEC_Object = MibTableColumn
cmPhyRxHEC = _CmPhyRxHEC_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 69, 1, 2, 1, 1, 5),
    _CmPhyRxHEC_Type()
)
cmPhyRxHEC.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmPhyRxHEC.setStatus("deprecated")
if mibBuilder.loadTexts:
    cmPhyRxHEC.setDescription("This object represents the lower word value of the counter associated with the number of CDL HEC errors encountered, in the receive direction. This object has a valid value only if the protocol type is gigabitEthernet/ tenGigabitEthernet. For all other protocols, this object is not applicable. NOTE: The object cmPhyRxHECOverflow contains the higher 32 bits of this counter value. SNMP v2c or v3 managers can use the cmPhyHCRxHEC object directly which is a 64 bit counter. This object has been deprecated since a similar object has been defined in the CISCO-CDL-MIB.")
_CmPhyRxHECOverflow_Type = Counter32
_CmPhyRxHECOverflow_Object = MibTableColumn
cmPhyRxHECOverflow = _CmPhyRxHECOverflow_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 69, 1, 2, 1, 1, 6),
    _CmPhyRxHECOverflow_Type()
)
cmPhyRxHECOverflow.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmPhyRxHECOverflow.setStatus("deprecated")
if mibBuilder.loadTexts:
    cmPhyRxHECOverflow.setDescription("This object represents the high word value of the counter associated with the number of CDL HEC errors encountered, in the receive direction. This object has a valid value only if the protocol type is gigabitEthernet/ tenGigabitEthernet. For all other protocols, this object is not applicable. NOTE: The object cmPhyRxHEC contains the lower 32 bits of this counter value. If the error count is greater than 4,294,967,295 the higher word value will be stored in this object. SNMP v2c or v3 managers can use the cmPhyHCRxHEC object directly which is a 64 bit counter. This object has been deprecated since a similar object has been defined in the CISCO-CDL-MIB.")
_CmPhyHCRxHEC_Type = Counter64
_CmPhyHCRxHEC_Object = MibTableColumn
cmPhyHCRxHEC = _CmPhyHCRxHEC_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 69, 1, 2, 1, 1, 7),
    _CmPhyHCRxHEC_Type()
)
cmPhyHCRxHEC.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmPhyHCRxHEC.setStatus("deprecated")
if mibBuilder.loadTexts:
    cmPhyHCRxHEC.setDescription("This object represents the counter associated with the number of CDL HEC errors encountered, in the receive direction. This object has a valid value only if the medium type is gigabitEthernet/ tenGigabitEthernet. For all other media, this object is not applicable. This is a High Capacity (64 bit) version of the cmPhyRxHEC counter. This object has been deprecated since a similar object has been defined in the CISCO-CDL-MIB.")
_CmPhyRxCRC_Type = Counter32
_CmPhyRxCRC_Object = MibTableColumn
cmPhyRxCRC = _CmPhyRxCRC_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 69, 1, 2, 1, 1, 8),
    _CmPhyRxCRC_Type()
)
cmPhyRxCRC.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmPhyRxCRC.setStatus("current")
if mibBuilder.loadTexts:
    cmPhyRxCRC.setDescription("This object represents the lower word value of the counter associated with CRC errors. This object has a valid value only for interfaces that provide CRC error monitoring. NOTE: The object cmPhyRxCRCOverflow contains the higher 32 bits of this counter value. SNMP v2c or v3 managers can use the cmPhyHCRxCRC object directly which is a 64 bit counter.")
_CmPhyRxCRCOverflow_Type = Counter32
_CmPhyRxCRCOverflow_Object = MibTableColumn
cmPhyRxCRCOverflow = _CmPhyRxCRCOverflow_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 69, 1, 2, 1, 1, 9),
    _CmPhyRxCRCOverflow_Type()
)
cmPhyRxCRCOverflow.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmPhyRxCRCOverflow.setStatus("current")
if mibBuilder.loadTexts:
    cmPhyRxCRCOverflow.setDescription("This object represents the higher word value of the counter associated with CRC errors. This object has a valid value only for interfaces that provide CRC error monitoring. NOTE: The object cmPhyRxCRC contains the lower 32 bits of this counter value. If the error count is greater than 4,294,967,295 the higher word value will be stored in this object. SNMP v2c or v3 managers can use the cmPhyHCRxCRC object directly which is a 64 bit counter.")
_CmPhyHCRxCRC_Type = Counter64
_CmPhyHCRxCRC_Object = MibTableColumn
cmPhyHCRxCRC = _CmPhyHCRxCRC_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 69, 1, 2, 1, 1, 10),
    _CmPhyHCRxCRC_Type()
)
cmPhyHCRxCRC.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmPhyHCRxCRC.setStatus("current")
if mibBuilder.loadTexts:
    cmPhyHCRxCRC.setDescription("This object represents the counter associated with CRC errors. This object has a valid value only for interfaces that provide CRC error monitoring. This is a High Capacity (64 bit) version of the cmPhyRxCRC counter.")
_CmPhyTxEncapFarEndPktErrors_Type = Counter32
_CmPhyTxEncapFarEndPktErrors_Object = MibTableColumn
cmPhyTxEncapFarEndPktErrors = _CmPhyTxEncapFarEndPktErrors_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 69, 1, 2, 1, 1, 11),
    _CmPhyTxEncapFarEndPktErrors_Type()
)
cmPhyTxEncapFarEndPktErrors.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmPhyTxEncapFarEndPktErrors.setStatus("current")
if mibBuilder.loadTexts:
    cmPhyTxEncapFarEndPktErrors.setDescription("This object represents the lower word value of the counter associated with ingress error indications from the far end of an Ethernet network, where an ESCON stream is encapsulated in Ethernet packets. This counter is incremented whenever an ESCON packet or control character has 8b/10b code violations or running disparity errors in the ingress direction at the far end of the Ethernet network. This object has a valid value only for ESCON interfaces where Ethernet encapsulation is performed. NOTE: The object cmPhyTxEncapFarEndPktErrOverflow contains the higher 32 bits of this counter value. SNMP v2c or v3 managers can use the cmPhyHCTxEsconPktInd object directly which is a 64 bit counter.")
_CmPhyTxEncapFarEndPktErrOverflow_Type = Counter32
_CmPhyTxEncapFarEndPktErrOverflow_Object = MibTableColumn
cmPhyTxEncapFarEndPktErrOverflow = _CmPhyTxEncapFarEndPktErrOverflow_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 69, 1, 2, 1, 1, 12),
    _CmPhyTxEncapFarEndPktErrOverflow_Type()
)
cmPhyTxEncapFarEndPktErrOverflow.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmPhyTxEncapFarEndPktErrOverflow.setStatus("current")
if mibBuilder.loadTexts:
    cmPhyTxEncapFarEndPktErrOverflow.setDescription("This object represents the higher word value of the counter associated with ingress error indications from the far end of an Ethernet network, where an ESCON stream is encapsulated in Ethernet packets. This counter is incremented whenever an ESCON packet or control character has 8b/10b code violations or running disparity errors in the ingress direction at the far end of the Ethernet network. This object has a valid value only for ESCON interfaces where Ethernet encapsulation is performed. NOTE: The object cmPhyTxEncapFarEndPktErrors contains the lower 32 bits of this counter value. SNMP v2c or v3 managers can use the cmPhyHCTxEsconPktInd object directly which is a 64 bit counter.")
_CmPhyHCTxEncapFarEndPktErrors_Type = Counter64
_CmPhyHCTxEncapFarEndPktErrors_Object = MibTableColumn
cmPhyHCTxEncapFarEndPktErrors = _CmPhyHCTxEncapFarEndPktErrors_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 69, 1, 2, 1, 1, 13),
    _CmPhyHCTxEncapFarEndPktErrors_Type()
)
cmPhyHCTxEncapFarEndPktErrors.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmPhyHCTxEncapFarEndPktErrors.setStatus("current")
if mibBuilder.loadTexts:
    cmPhyHCTxEncapFarEndPktErrors.setDescription("This object represents the counter associated with ESCON ingress error indications from the far end of an Ethernet network, where an ESCON stream is encapsulated in Ethernet packets. This counter is incremented whenever an ESCON packet or control character has 8b/10b code violations or running disparity errors in the ingress direction at the far end of the Ethernet network. This object has a valid value only for ESCON interfaces where Ethernet encapsulation is performed. This is a High Capacity (64 bit) version of the cmPhyTxEncapFarEndPktErrors counter.")
_CmPhySonetSectionTrace_ObjectIdentity = ObjectIdentity
cmPhySonetSectionTrace = _CmPhySonetSectionTrace_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 69, 1, 3)
)
_CmPhySonetSectionTraceTable_Object = MibTable
cmPhySonetSectionTraceTable = _CmPhySonetSectionTraceTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 69, 1, 3, 1)
)
if mibBuilder.loadTexts:
    cmPhySonetSectionTraceTable.setStatus("current")
if mibBuilder.loadTexts:
    cmPhySonetSectionTraceTable.setDescription("This table provides objects for monitoring the J0 bytes of a SONET or SDH section.")
_CmPhySonetSectionTraceEntry_Object = MibTableRow
cmPhySonetSectionTraceEntry = _CmPhySonetSectionTraceEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 69, 1, 3, 1, 1)
)
cmPhySonetSectionTraceEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    cmPhySonetSectionTraceEntry.setStatus("current")
if mibBuilder.loadTexts:
    cmPhySonetSectionTraceEntry.setDescription("An entry in the cmPhySonetSectionTraceTable is created when the value of the cmPhyIfProtocol object is set to 'sonet' and the value of cmPhyIfMonitor is set to 'true'.")


class _CmPhySonetSectionTraceReceived_Type(OctetString):
    """Custom type cmPhySonetSectionTraceReceived based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 0),
        ValueSizeConstraint(16, 16),
        ValueSizeConstraint(64, 64),
    )


_CmPhySonetSectionTraceReceived_Type.__name__ = "OctetString"
_CmPhySonetSectionTraceReceived_Object = MibTableColumn
cmPhySonetSectionTraceReceived = _CmPhySonetSectionTraceReceived_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 69, 1, 3, 1, 1, 1),
    _CmPhySonetSectionTraceReceived_Type()
)
cmPhySonetSectionTraceReceived.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmPhySonetSectionTraceReceived.setStatus("current")
if mibBuilder.loadTexts:
    cmPhySonetSectionTraceReceived.setDescription("This object displays the SONET or SDH section trace bytes received at the interface.")


class _CmPhySonetSectionTraceExpected_Type(OctetString):
    """Custom type cmPhySonetSectionTraceExpected based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 0),
        ValueSizeConstraint(16, 16),
        ValueSizeConstraint(64, 64),
    )


_CmPhySonetSectionTraceExpected_Type.__name__ = "OctetString"
_CmPhySonetSectionTraceExpected_Object = MibTableColumn
cmPhySonetSectionTraceExpected = _CmPhySonetSectionTraceExpected_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 69, 1, 3, 1, 1, 2),
    _CmPhySonetSectionTraceExpected_Type()
)
cmPhySonetSectionTraceExpected.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cmPhySonetSectionTraceExpected.setStatus("current")
if mibBuilder.loadTexts:
    cmPhySonetSectionTraceExpected.setDescription("This object defines the SONET or SDH section trace bytes to be expected at the interface. The default value of this object will be a zero length string.")
_CiscoMetroPhyMIBConformance_ObjectIdentity = ObjectIdentity
ciscoMetroPhyMIBConformance = _CiscoMetroPhyMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 69, 3)
)
_CiscoMetroPhyMIBCompliances_ObjectIdentity = ObjectIdentity
ciscoMetroPhyMIBCompliances = _CiscoMetroPhyMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 69, 3, 1)
)
_CiscoMetroPhyMIBGroups_ObjectIdentity = ObjectIdentity
ciscoMetroPhyMIBGroups = _CiscoMetroPhyMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 69, 3, 2)
)

# Managed Objects groups

cmPhyIfGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 69, 3, 2, 1)
)
cmPhyIfGroup.setObjects(
      *(("CISCO-METRO-PHY-MIB", "cmPhyIfMode"),
        ("CISCO-METRO-PHY-MIB", "cmPhyIfProtocol"),
        ("CISCO-METRO-PHY-MIB", "cmPhyIfClockRate"),
        ("CISCO-METRO-PHY-MIB", "cmPhyIfMonitor"),
        ("CISCO-METRO-PHY-MIB", "cmPhyIfLoopback"),
        ("CISCO-METRO-PHY-MIB", "cmPhyIfOFC"),
        ("CISCO-METRO-PHY-MIB", "cmPhyIfLaserSafetyControl"),
        ("CISCO-METRO-PHY-MIB", "cmPhyIfForwardLaserControl"))
)
if mibBuilder.loadTexts:
    cmPhyIfGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    cmPhyIfGroup.setDescription("The collection of objects to allow configurations and give information related to the physical layer characteristics of an interface.")

cmPhyStatisticsGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 69, 3, 2, 2)
)
cmPhyStatisticsGroup.setObjects(
      *(("CISCO-METRO-PHY-MIB", "cmPhyRxPower"),
        ("CISCO-METRO-PHY-MIB", "cmPhyRxCVRD"),
        ("CISCO-METRO-PHY-MIB", "cmPhyRxCVRDOverflow"),
        ("CISCO-METRO-PHY-MIB", "cmPhyHCRxCVRD"),
        ("CISCO-METRO-PHY-MIB", "cmPhyRxHEC"),
        ("CISCO-METRO-PHY-MIB", "cmPhyRxHECOverflow"),
        ("CISCO-METRO-PHY-MIB", "cmPhyHCRxHEC"))
)
if mibBuilder.loadTexts:
    cmPhyStatisticsGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    cmPhyStatisticsGroup.setDescription("The collection of objects used to monitor the protocol error counters on the client side and the power level received on the trunk side.")

cmPhySonetSectionTraceGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 69, 3, 2, 3)
)
cmPhySonetSectionTraceGroup.setObjects(
      *(("CISCO-METRO-PHY-MIB", "cmPhySonetSectionTraceReceived"),
        ("CISCO-METRO-PHY-MIB", "cmPhySonetSectionTraceExpected"))
)
if mibBuilder.loadTexts:
    cmPhySonetSectionTraceGroup.setStatus("current")
if mibBuilder.loadTexts:
    cmPhySonetSectionTraceGroup.setDescription("The objects used for monitoring the SONET section trace bytes.")

cmPhyIf2Group = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 69, 3, 2, 4)
)
cmPhyIf2Group.setObjects(
      *(("CISCO-METRO-PHY-MIB", "cmPhyIfMode"),
        ("CISCO-METRO-PHY-MIB", "cmPhyIfProtocol"),
        ("CISCO-METRO-PHY-MIB", "cmPhyIfClockRate"),
        ("CISCO-METRO-PHY-MIB", "cmPhyIfMonitor"),
        ("CISCO-METRO-PHY-MIB", "cmPhyIfLoopback"),
        ("CISCO-METRO-PHY-MIB", "cmPhyIfOFC"))
)
if mibBuilder.loadTexts:
    cmPhyIf2Group.setStatus("current")
if mibBuilder.loadTexts:
    cmPhyIf2Group.setDescription("The collection of objects to allow configurations and give information related to the physical layer characteristics of an interface.")

cmPhyCVRDErrorsGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 69, 3, 2, 5)
)
cmPhyCVRDErrorsGroup.setObjects(
      *(("CISCO-METRO-PHY-MIB", "cmPhyRxCVRD"),
        ("CISCO-METRO-PHY-MIB", "cmPhyRxCVRDOverflow"),
        ("CISCO-METRO-PHY-MIB", "cmPhyHCRxCVRD"))
)
if mibBuilder.loadTexts:
    cmPhyCVRDErrorsGroup.setStatus("current")
if mibBuilder.loadTexts:
    cmPhyCVRDErrorsGroup.setDescription("The collection of objects used to monitor the code violation and running disparity error counters.")

cmPhyCRCErrorsGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 69, 3, 2, 6)
)
cmPhyCRCErrorsGroup.setObjects(
      *(("CISCO-METRO-PHY-MIB", "cmPhyRxCRC"),
        ("CISCO-METRO-PHY-MIB", "cmPhyRxCRCOverflow"),
        ("CISCO-METRO-PHY-MIB", "cmPhyHCRxCRC"))
)
if mibBuilder.loadTexts:
    cmPhyCRCErrorsGroup.setStatus("current")
if mibBuilder.loadTexts:
    cmPhyCRCErrorsGroup.setDescription("The collection of objects used to monitor CRC error counters.")

cmPhyEncapFarEndPktErrorsGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 69, 3, 2, 7)
)
cmPhyEncapFarEndPktErrorsGroup.setObjects(
      *(("CISCO-METRO-PHY-MIB", "cmPhyTxEncapFarEndPktErrors"),
        ("CISCO-METRO-PHY-MIB", "cmPhyTxEncapFarEndPktErrOverflow"),
        ("CISCO-METRO-PHY-MIB", "cmPhyHCTxEncapFarEndPktErrors"))
)
if mibBuilder.loadTexts:
    cmPhyEncapFarEndPktErrorsGroup.setStatus("current")
if mibBuilder.loadTexts:
    cmPhyEncapFarEndPktErrorsGroup.setDescription("The collection of objects used to monitor the far end ingress error indication counters for Ethernet- encapsulated ESCON streams.")

cmPhyIfTxBufferSizeGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 69, 3, 2, 8)
)
cmPhyIfTxBufferSizeGroup.setObjects(
    ("CISCO-METRO-PHY-MIB", "cmPhyIfTxBufferSize")
)
if mibBuilder.loadTexts:
    cmPhyIfTxBufferSizeGroup.setStatus("current")
if mibBuilder.loadTexts:
    cmPhyIfTxBufferSizeGroup.setDescription("The collection of objects used to control size of transmit buffer.")

cmPhyIfAutoNegGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 69, 3, 2, 9)
)
cmPhyIfAutoNegGroup.setObjects(
    ("CISCO-METRO-PHY-MIB", "cmPhyIfAutoNegotiation")
)
if mibBuilder.loadTexts:
    cmPhyIfAutoNegGroup.setStatus("current")
if mibBuilder.loadTexts:
    cmPhyIfAutoNegGroup.setDescription("The collection of objects used to control auto negotiation behavior.")

cmPhyIfGroupSup1 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 69, 3, 2, 10)
)
cmPhyIfGroupSup1.setObjects(
    ("CISCO-METRO-PHY-MIB", "cmPhyIfTransType")
)
if mibBuilder.loadTexts:
    cmPhyIfGroupSup1.setStatus("current")
if mibBuilder.loadTexts:
    cmPhyIfGroupSup1.setDescription("The object that gives information related to transmission types on the client interface.")

cmPhyIfRateGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 69, 3, 2, 11)
)
cmPhyIfRateGroup.setObjects(
      *(("CISCO-METRO-PHY-MIB", "cmPhyIfRate"),
        ("CISCO-METRO-PHY-MIB", "cmPhyIfNegotiatedRate"))
)
if mibBuilder.loadTexts:
    cmPhyIfRateGroup.setStatus("current")
if mibBuilder.loadTexts:
    cmPhyIfRateGroup.setDescription("The collection of objects that are used to retrieve and configure the various interface rates.")

cmPhyIfClientOvsGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 69, 3, 2, 12)
)
cmPhyIfClientOvsGroup.setObjects(
    ("CISCO-METRO-PHY-MIB", "cmPhyIfOverSubscription")
)
if mibBuilder.loadTexts:
    cmPhyIfClientOvsGroup.setStatus("current")
if mibBuilder.loadTexts:
    cmPhyIfClientOvsGroup.setDescription("The collection of objects to allow the oversubscription configurations on an interface.")

cmPhyIfClientSubrateGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 69, 3, 2, 13)
)
cmPhyIfClientSubrateGroup.setObjects(
      *(("CISCO-METRO-PHY-MIB", "cmPhyIfClientSubrate"),
        ("CISCO-METRO-PHY-MIB", "cmPhyIfClientSubrateLock"))
)
if mibBuilder.loadTexts:
    cmPhyIfClientSubrateGroup.setStatus("current")
if mibBuilder.loadTexts:
    cmPhyIfClientSubrateGroup.setDescription("The collection of objects to allow the configurations related to the subrating on an interface.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

cmPhyMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 10, 69, 3, 1, 1)
)
cmPhyMIBCompliance.setObjects(
      *(("CISCO-METRO-PHY-MIB", "cmPhyIfGroup"),
        ("CISCO-METRO-PHY-MIB", "cmPhyStatisticsGroup"),
        ("CISCO-METRO-PHY-MIB", "cmPhySonetSectionTraceGroup"))
)
if mibBuilder.loadTexts:
    cmPhyMIBCompliance.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    cmPhyMIBCompliance.setDescription("The compliance statement for platforms that monitor the operating status with respect to error counters, for the physical layer.")

cmPhyMIBCompliance2 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 10, 69, 3, 1, 2)
)
cmPhyMIBCompliance2.setObjects(
      *(("CISCO-METRO-PHY-MIB", "cmPhyIf2Group"),
        ("CISCO-METRO-PHY-MIB", "cmPhyCVRDErrorsGroup"),
        ("CISCO-METRO-PHY-MIB", "cmPhyCRCErrorsGroup"),
        ("CISCO-METRO-PHY-MIB", "cmPhyEncapFarEndPktErrorsGroup"),
        ("CISCO-METRO-PHY-MIB", "cmPhySonetSectionTraceGroup"))
)
if mibBuilder.loadTexts:
    cmPhyMIBCompliance2.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    cmPhyMIBCompliance2.setDescription("The compliance statement for platforms that monitor the operating status with respect to error counters, for the physical layer.")

cmPhyMIBCompliance3 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 10, 69, 3, 1, 3)
)
cmPhyMIBCompliance3.setObjects(
      *(("CISCO-METRO-PHY-MIB", "cmPhyIf2Group"),
        ("CISCO-METRO-PHY-MIB", "cmPhyCVRDErrorsGroup"),
        ("CISCO-METRO-PHY-MIB", "cmPhyCRCErrorsGroup"),
        ("CISCO-METRO-PHY-MIB", "cmPhyEncapFarEndPktErrorsGroup"),
        ("CISCO-METRO-PHY-MIB", "cmPhySonetSectionTraceGroup"),
        ("CISCO-METRO-PHY-MIB", "cmPhyIfTxBufferSizeGroup"))
)
if mibBuilder.loadTexts:
    cmPhyMIBCompliance3.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    cmPhyMIBCompliance3.setDescription("The compliance statement for platforms that monitor the operating status with respect to error counters, for the physical layer.")

cmPhyMIBComplianceRev4 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 10, 69, 3, 1, 4)
)
cmPhyMIBComplianceRev4.setObjects(
      *(("CISCO-METRO-PHY-MIB", "cmPhyIf2Group"),
        ("CISCO-METRO-PHY-MIB", "cmPhyCVRDErrorsGroup"),
        ("CISCO-METRO-PHY-MIB", "cmPhyCRCErrorsGroup"),
        ("CISCO-METRO-PHY-MIB", "cmPhyEncapFarEndPktErrorsGroup"),
        ("CISCO-METRO-PHY-MIB", "cmPhySonetSectionTraceGroup"),
        ("CISCO-METRO-PHY-MIB", "cmPhyIfTxBufferSizeGroup"),
        ("CISCO-METRO-PHY-MIB", "cmPhyIfAutoNegGroup"))
)
if mibBuilder.loadTexts:
    cmPhyMIBComplianceRev4.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    cmPhyMIBComplianceRev4.setDescription("The compliance statement for platforms that monitor the operating status with respect to error counters, for the physical layer.")

cmPhyMIBComplianceRev5 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 10, 69, 3, 1, 5)
)
cmPhyMIBComplianceRev5.setObjects(
      *(("CISCO-METRO-PHY-MIB", "cmPhyIf2Group"),
        ("CISCO-METRO-PHY-MIB", "cmPhyCVRDErrorsGroup"),
        ("CISCO-METRO-PHY-MIB", "cmPhyCRCErrorsGroup"),
        ("CISCO-METRO-PHY-MIB", "cmPhyEncapFarEndPktErrorsGroup"),
        ("CISCO-METRO-PHY-MIB", "cmPhySonetSectionTraceGroup"),
        ("CISCO-METRO-PHY-MIB", "cmPhyIfTxBufferSizeGroup"),
        ("CISCO-METRO-PHY-MIB", "cmPhyIfAutoNegGroup"),
        ("CISCO-METRO-PHY-MIB", "cmPhyIfGroupSup1"))
)
if mibBuilder.loadTexts:
    cmPhyMIBComplianceRev5.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    cmPhyMIBComplianceRev5.setDescription("The compliance statement for platforms that monitor the operating status with respect to error counters, for the physical layer.")

cmPhyMIBComplianceRev6 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 10, 69, 3, 1, 6)
)
cmPhyMIBComplianceRev6.setObjects(
      *(("CISCO-METRO-PHY-MIB", "cmPhyIf2Group"),
        ("CISCO-METRO-PHY-MIB", "cmPhyCVRDErrorsGroup"),
        ("CISCO-METRO-PHY-MIB", "cmPhyCRCErrorsGroup"),
        ("CISCO-METRO-PHY-MIB", "cmPhyEncapFarEndPktErrorsGroup"),
        ("CISCO-METRO-PHY-MIB", "cmPhySonetSectionTraceGroup"),
        ("CISCO-METRO-PHY-MIB", "cmPhyIfTxBufferSizeGroup"),
        ("CISCO-METRO-PHY-MIB", "cmPhyIfAutoNegGroup"),
        ("CISCO-METRO-PHY-MIB", "cmPhyIfGroupSup1"),
        ("CISCO-METRO-PHY-MIB", "cmPhyIfRateGroup"),
        ("CISCO-METRO-PHY-MIB", "cmPhyIfClientOvsGroup"),
        ("CISCO-METRO-PHY-MIB", "cmPhyIfClientSubrateGroup"))
)
if mibBuilder.loadTexts:
    cmPhyMIBComplianceRev6.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cmPhyMIBComplianceRev6.setDescription("The compliance statement for platforms that monitor the operating status with respect to error counters, for the physical layer.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-METRO-PHY-MIB",
    **{"TransmissionType": TransmissionType,
       "ProtocolType": ProtocolType,
       "TriValue": TriValue,
       "CmRateType": CmRateType,
       "CmNegotiatedRateType": CmNegotiatedRateType,
       "ciscoMetroPhyMIB": ciscoMetroPhyMIB,
       "ciscoMetroPhyMIBObjects": ciscoMetroPhyMIBObjects,
       "cmPhyIf": cmPhyIf,
       "cmPhyIfTable": cmPhyIfTable,
       "cmPhyIfEntry": cmPhyIfEntry,
       "cmPhyIfMode": cmPhyIfMode,
       "cmPhyIfProtocol": cmPhyIfProtocol,
       "cmPhyIfClockRate": cmPhyIfClockRate,
       "cmPhyIfMonitor": cmPhyIfMonitor,
       "cmPhyIfLoopback": cmPhyIfLoopback,
       "cmPhyIfOFC": cmPhyIfOFC,
       "cmPhyIfLaserSafetyControl": cmPhyIfLaserSafetyControl,
       "cmPhyIfForwardLaserControl": cmPhyIfForwardLaserControl,
       "cmPhyIfTxBufferSize": cmPhyIfTxBufferSize,
       "cmPhyIfAutoNegotiation": cmPhyIfAutoNegotiation,
       "cmPhyIfTransType": cmPhyIfTransType,
       "cmPhyIfRate": cmPhyIfRate,
       "cmPhyIfNegotiatedRate": cmPhyIfNegotiatedRate,
       "cmPhyIfOverSubscription": cmPhyIfOverSubscription,
       "cmPhyIfClientSubrate": cmPhyIfClientSubrate,
       "cmPhyIfClientSubrateLock": cmPhyIfClientSubrateLock,
       "cmPhyStatistics": cmPhyStatistics,
       "cmPhyStatisticsTable": cmPhyStatisticsTable,
       "cmPhyStatisticsEntry": cmPhyStatisticsEntry,
       "cmPhyRxPower": cmPhyRxPower,
       "cmPhyRxCVRD": cmPhyRxCVRD,
       "cmPhyRxCVRDOverflow": cmPhyRxCVRDOverflow,
       "cmPhyHCRxCVRD": cmPhyHCRxCVRD,
       "cmPhyRxHEC": cmPhyRxHEC,
       "cmPhyRxHECOverflow": cmPhyRxHECOverflow,
       "cmPhyHCRxHEC": cmPhyHCRxHEC,
       "cmPhyRxCRC": cmPhyRxCRC,
       "cmPhyRxCRCOverflow": cmPhyRxCRCOverflow,
       "cmPhyHCRxCRC": cmPhyHCRxCRC,
       "cmPhyTxEncapFarEndPktErrors": cmPhyTxEncapFarEndPktErrors,
       "cmPhyTxEncapFarEndPktErrOverflow": cmPhyTxEncapFarEndPktErrOverflow,
       "cmPhyHCTxEncapFarEndPktErrors": cmPhyHCTxEncapFarEndPktErrors,
       "cmPhySonetSectionTrace": cmPhySonetSectionTrace,
       "cmPhySonetSectionTraceTable": cmPhySonetSectionTraceTable,
       "cmPhySonetSectionTraceEntry": cmPhySonetSectionTraceEntry,
       "cmPhySonetSectionTraceReceived": cmPhySonetSectionTraceReceived,
       "cmPhySonetSectionTraceExpected": cmPhySonetSectionTraceExpected,
       "ciscoMetroPhyMIBConformance": ciscoMetroPhyMIBConformance,
       "ciscoMetroPhyMIBCompliances": ciscoMetroPhyMIBCompliances,
       "cmPhyMIBCompliance": cmPhyMIBCompliance,
       "cmPhyMIBCompliance2": cmPhyMIBCompliance2,
       "cmPhyMIBCompliance3": cmPhyMIBCompliance3,
       "cmPhyMIBComplianceRev4": cmPhyMIBComplianceRev4,
       "cmPhyMIBComplianceRev5": cmPhyMIBComplianceRev5,
       "cmPhyMIBComplianceRev6": cmPhyMIBComplianceRev6,
       "ciscoMetroPhyMIBGroups": ciscoMetroPhyMIBGroups,
       "cmPhyIfGroup": cmPhyIfGroup,
       "cmPhyStatisticsGroup": cmPhyStatisticsGroup,
       "cmPhySonetSectionTraceGroup": cmPhySonetSectionTraceGroup,
       "cmPhyIf2Group": cmPhyIf2Group,
       "cmPhyCVRDErrorsGroup": cmPhyCVRDErrorsGroup,
       "cmPhyCRCErrorsGroup": cmPhyCRCErrorsGroup,
       "cmPhyEncapFarEndPktErrorsGroup": cmPhyEncapFarEndPktErrorsGroup,
       "cmPhyIfTxBufferSizeGroup": cmPhyIfTxBufferSizeGroup,
       "cmPhyIfAutoNegGroup": cmPhyIfAutoNegGroup,
       "cmPhyIfGroupSup1": cmPhyIfGroupSup1,
       "cmPhyIfRateGroup": cmPhyIfRateGroup,
       "cmPhyIfClientOvsGroup": cmPhyIfClientOvsGroup,
       "cmPhyIfClientSubrateGroup": cmPhyIfClientSubrateGroup}
)
