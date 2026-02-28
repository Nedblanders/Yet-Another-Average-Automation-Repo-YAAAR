# SNMP MIB module (CISCO-VOICE-ANALOG-IF-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-VOICE-ANALOG-IF-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 19:15:22 2026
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

ciscoVoiceAnalogIfMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 62)
)
if mibBuilder.loadTexts:
    ciscoVoiceAnalogIfMIB.setRevisions(
        ("2005-10-03 00:00",
         "2004-10-14 00:00",
         "2004-01-15 00:00",
         "2002-08-03 00:00",
         "2002-07-29 00:00",
         "2002-01-21 00:00")
    )
if mibBuilder.loadTexts:
    ciscoVoiceAnalogIfMIB.setLastUpdated("200510030000Z")
if mibBuilder.loadTexts:
    ciscoVoiceAnalogIfMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoVoiceAnalogIfMIB.setContactInfo(" Cisco Systems Customer Service Postal: 170 W. Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-voice@cisco.com")
if mibBuilder.loadTexts:
    ciscoVoiceAnalogIfMIB.setDescription("Analog Voice Interface MIB module. This MIB manages the E&M, FXO, FXS Interfaces in the router. ")


# Types definitions


# TEXTUAL-CONVENTIONS



class InterfaceDialType(TextualConvention, Integer32):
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
        *(("dtmf", 1),
          ("pulse", 2),
          ("mf", 3))
    )

    if mibBuilder.loadTexts:
        description = "Specifies the out dialing type of E&M interface and FXO type interfaces. dtmf - DTMF digit. pulse - pulse. mf - mf digit. "


# MIB Managed Objects in the order of their OIDs

_CvaIfObjects_ObjectIdentity = ObjectIdentity
cvaIfObjects = _CvaIfObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 62, 1)
)
_CvaIfGeneralObjects_ObjectIdentity = ObjectIdentity
cvaIfGeneralObjects = _CvaIfGeneralObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 62, 1, 1)
)
_CvaIfCfgTable_Object = MibTable
cvaIfCfgTable = _CvaIfCfgTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 62, 1, 1, 1)
)
if mibBuilder.loadTexts:
    cvaIfCfgTable.setStatus("current")
if mibBuilder.loadTexts:
    cvaIfCfgTable.setDescription("The Analog Voice Standard Configuration Table. It contains the standard configuration information of the analog telephony interface. ")
_CvaIfCfgEntry_Object = MibTableRow
cvaIfCfgEntry = _CvaIfCfgEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 62, 1, 1, 1, 1)
)
cvaIfCfgEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    cvaIfCfgEntry.setStatus("current")
if mibBuilder.loadTexts:
    cvaIfCfgEntry.setDescription("An entry in the configuration table for each voice analog interface. The entry is created when the voice analog hardware is detected. ")


class _CvaIfCfgImpedance_Type(Integer32):
    """Custom type cvaIfCfgImpedance based on Integer32"""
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
        *(("other", 1),
          ("ohms600Real", 2),
          ("ohms600Complex", 3),
          ("ohms900Complex", 4),
          ("ohmsComplex1", 5),
          ("ohmsComplex2", 6))
    )


_CvaIfCfgImpedance_Type.__name__ = "Integer32"
_CvaIfCfgImpedance_Object = MibTableColumn
cvaIfCfgImpedance = _CvaIfCfgImpedance_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 62, 1, 1, 1, 1, 1),
    _CvaIfCfgImpedance_Type()
)
cvaIfCfgImpedance.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cvaIfCfgImpedance.setStatus("current")
if mibBuilder.loadTexts:
    cvaIfCfgImpedance.setDescription("Specifies the terminating impedance of voice analog interfaces. other - none of the following; arbitrary, within limits, for special cases. ohms600Real - 600 Ohms. ohms600Complex - 600 Ohms + 2.16uF ohms900Complex - 900 Ohms + 2.16uF. ohmsComplex1 - complex 1; 220 Ohms + 820 Ohms || 115nF. This impedance is primarily used in Germany. ohmsComplex2 - complex 2; 270 Ohms + 750 Ohms || 150nF. This impedance is primarily used in United Kingdom and Sweden. ")
_CvaIfCfgIntegratedDSP_Type = TruthValue
_CvaIfCfgIntegratedDSP_Object = MibTableColumn
cvaIfCfgIntegratedDSP = _CvaIfCfgIntegratedDSP_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 62, 1, 1, 1, 1, 2),
    _CvaIfCfgIntegratedDSP_Type()
)
cvaIfCfgIntegratedDSP.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvaIfCfgIntegratedDSP.setStatus("current")
if mibBuilder.loadTexts:
    cvaIfCfgIntegratedDSP.setDescription("Indicates whether the interface has an integrated Digital Signal processing (DSP) unit. ")
_CvaIfStatusTable_Object = MibTable
cvaIfStatusTable = _CvaIfStatusTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 62, 1, 1, 2)
)
if mibBuilder.loadTexts:
    cvaIfStatusTable.setStatus("current")
if mibBuilder.loadTexts:
    cvaIfStatusTable.setDescription("The Analog Voice Status Table. It contains general information about the status of Analog Telephony interface including the error statistics. ")
_CvaIfStatusEntry_Object = MibTableRow
cvaIfStatusEntry = _CvaIfStatusEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 62, 1, 1, 2, 1)
)
if mibBuilder.loadTexts:
    cvaIfStatusEntry.setStatus("current")
if mibBuilder.loadTexts:
    cvaIfStatusEntry.setDescription("An entry in the status table for each Analog voice interface. ")


class _CvaIfStatusInfoType_Type(Integer32):
    """Custom type cvaIfStatusInfoType based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("none", 1),
          ("voice", 2),
          ("g3Fax", 3))
    )


_CvaIfStatusInfoType_Type.__name__ = "Integer32"
_CvaIfStatusInfoType_Object = MibTableColumn
cvaIfStatusInfoType = _CvaIfStatusInfoType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 62, 1, 1, 2, 1, 1),
    _CvaIfStatusInfoType_Type()
)
cvaIfStatusInfoType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvaIfStatusInfoType.setStatus("current")
if mibBuilder.loadTexts:
    cvaIfStatusInfoType.setDescription("The information transfer services for the current or last call. none - no information transfer service voice - analog voice. g3Fax - Group 3 FAX. ")


class _CvaIfMaintenanceMode_Type(Integer32):
    """Custom type cvaIfMaintenanceMode based on Integer32"""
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
        *(("none", 1),
          ("hostCompressedLoopback", 2),
          ("hostUncompressedLoopback", 3),
          ("ifCompressedLoopback", 4),
          ("ifUncompressedLoopback", 5))
    )


_CvaIfMaintenanceMode_Type.__name__ = "Integer32"
_CvaIfMaintenanceMode_Object = MibTableColumn
cvaIfMaintenanceMode = _CvaIfMaintenanceMode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 62, 1, 1, 2, 1, 2),
    _CvaIfMaintenanceMode_Type()
)
cvaIfMaintenanceMode.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvaIfMaintenanceMode.setStatus("current")
if mibBuilder.loadTexts:
    cvaIfMaintenanceMode.setDescription("Indicates the maintenance modes of the Analog voice interface. Managed system +=============+=============================+ | Voice | +===========+ telephony | <=====+ application +===+ CODEC +===end point +=== test IP | (Host) | . +===========+ .(Interface)| equipment backbone +=============+=============================+ . . Host ======>===+ . Compressed <======+ . . . Host ===================>======+ Uncompressed <======================+ . . Interface +========<========================== Compressed +==================================> . . Interface . +===<=============== Uncompressed . +==================> Compress Uncompress Loopback Loopback point point none(1) - the interface is not in maintenance mode. hostCompressedLoopback(2) - Host Compressed Loopback. This mode is set by the managed system to perform the compressed voice loopback test. The voice packet is passed by voice application to the interface associated CODEC. Instead of feeding these into the CODEC for decompression, they are immediately sent back to the voice application as if they had originated locally and been compressed. hostUncompressedLoopback(3) - Host Uncompressed Loopback. This mode is set by the managed system to perform the uncompressed voice loopback test. The voice packet is sent by voice application all the way through the interface associated CODEC and then turned around instead of being sent to the telephony endpoint. ifCompressedLoopback(4) - Interface Compressed Loopback. This mode is set by the managed system to perform the interface uncompressed voice loopback test for the external test equipment that is connected to the voice interface. The voice samples are sent from the test equipment all the way through the interface associated CODEC and then turned around instead of being sent to voice application. ifUncompressedLoopback(5) - Interface Uncompressed Loopback. This mode is set by the managed system to perform the interface uncompressed voice loopback test for the external test equipment that is connected to the voice interface. The voice samples are sent from the test equipment to the interface associated CODEC. Instead of feeding the voice samples into the CODEC for compression, they are immediately sent back to the telephony interface. ")
_CvaIfStatusSignalErrors_Type = Counter32
_CvaIfStatusSignalErrors_Object = MibTableColumn
cvaIfStatusSignalErrors = _CvaIfStatusSignalErrors_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 62, 1, 1, 2, 1, 3),
    _CvaIfStatusSignalErrors_Type()
)
cvaIfStatusSignalErrors.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvaIfStatusSignalErrors.setStatus("current")
if mibBuilder.loadTexts:
    cvaIfStatusSignalErrors.setDescription("Accumulated number of signaling protocol errors that are detected in the interface since system startup.")
_CvaIfEMObjects_ObjectIdentity = ObjectIdentity
cvaIfEMObjects = _CvaIfEMObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 62, 1, 2)
)
_CvaIfEMCfgTable_Object = MibTable
cvaIfEMCfgTable = _CvaIfEMCfgTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 62, 1, 2, 1)
)
if mibBuilder.loadTexts:
    cvaIfEMCfgTable.setStatus("current")
if mibBuilder.loadTexts:
    cvaIfEMCfgTable.setDescription("The E&M standard configuration table. It contains the current setting of E&M configurable parameters. ")
_CvaIfEMCfgEntry_Object = MibTableRow
cvaIfEMCfgEntry = _CvaIfEMCfgEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 62, 1, 2, 1, 1)
)
cvaIfEMCfgEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    cvaIfEMCfgEntry.setStatus("current")
if mibBuilder.loadTexts:
    cvaIfEMCfgEntry.setDescription("An entry in the standard configuration table for each E&M tie trunk interface.")


class _CvaIfEMCfgSignalType_Type(Integer32):
    """Custom type cvaIfEMCfgSignalType based on Integer32"""
    defaultValue = 1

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
        *(("winkStart", 1),
          ("immediateDial", 2),
          ("delayDial", 3),
          ("lmr", 4),
          ("fgd", 5),
          ("fgd-eana", 6))
    )


_CvaIfEMCfgSignalType_Type.__name__ = "Integer32"
_CvaIfEMCfgSignalType_Object = MibTableColumn
cvaIfEMCfgSignalType = _CvaIfEMCfgSignalType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 62, 1, 2, 1, 1, 1),
    _CvaIfEMCfgSignalType_Type()
)
cvaIfEMCfgSignalType.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cvaIfEMCfgSignalType.setStatus("current")
if mibBuilder.loadTexts:
    cvaIfEMCfgSignalType.setReference("EIA/TIA-464B: Sections 4.1.3.4.1 Signaling Protocols. ")
if mibBuilder.loadTexts:
    cvaIfEMCfgSignalType.setDescription("The signaling type of E&M tie trunk interface. winkStart - the calling side seizes the line by going off-hook on its E lead but waits for a short off-hook 'wink' indication on its M lead from the called side before sending address information as DTMF digits. immediateDial - the calling side seizes the line by going off-hook on its E lead and sends sends address information as DTMF digits. delayDial - the calling side seizes the line by going off-hook on its E lead. After a timing interval, the calling side looks at the supervision from the called side. If the supervision is on-hook, the calling side starts sending information as DTMF digits; otherwise, the calling side waits until the called side goes on-hook and then starts sending address information. lmr - the e&m port is used to interface with Land Mobil Radio system. The e-lead and m-lead are not used in the traditional way. fgd - Feature Group D is an access switched services that provides access to Local Exchange Carrier of the public switched network. It is supported in North America only based on E&M wink-start. fgd-eana - Exchange Access North American signalling protocol of Feature Group D. ")


class _CvaIfEMCfgOperation_Type(Integer32):
    """Custom type cvaIfEMCfgOperation based on Integer32"""
    defaultValue = 1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("twoWires", 1),
          ("fourWires", 2))
    )


_CvaIfEMCfgOperation_Type.__name__ = "Integer32"
_CvaIfEMCfgOperation_Object = MibTableColumn
cvaIfEMCfgOperation = _CvaIfEMCfgOperation_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 62, 1, 2, 1, 1, 2),
    _CvaIfEMCfgOperation_Type()
)
cvaIfEMCfgOperation.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cvaIfEMCfgOperation.setStatus("current")
if mibBuilder.loadTexts:
    cvaIfEMCfgOperation.setDescription("Specify the operation of the E&M signal. twoWires - 2-wire operation. fourWires - 4-wire operation. ")


class _CvaIfEMCfgType_Type(Integer32):
    """Custom type cvaIfEMCfgType based on Integer32"""
    defaultValue = 1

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
        *(("typeI", 1),
          ("typeII", 2),
          ("typeIII", 3),
          ("typeIV", 4),
          ("typeV", 5))
    )


_CvaIfEMCfgType_Type.__name__ = "Integer32"
_CvaIfEMCfgType_Object = MibTableColumn
cvaIfEMCfgType = _CvaIfEMCfgType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 62, 1, 2, 1, 1, 3),
    _CvaIfEMCfgType_Type()
)
cvaIfEMCfgType.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cvaIfEMCfgType.setStatus("current")
if mibBuilder.loadTexts:
    cvaIfEMCfgType.setReference("EIA/TIA-464B: Sections 4.2.3 E&M Lead Signaling. ")
if mibBuilder.loadTexts:
    cvaIfEMCfgType.setDescription("Specifies the E&M Lead Signaling type. LEGEND: V = -48V /\\/\\/ = detector/resister X = normally open relay contact + = normally closed relay contact G = ground SB = Signal Battery SG = Signal Ground typeI - Leads: E (output, relay to ground) M (input, referenced to ground) The tie line equipment (switch/router/etc) generates the E-signal to the PBX type grounding the E-lead. The tie line equipment detects the M-signal by detecting current flow to ground. A common ground must exist between the line equipment and the PBX. PBX | TIE LINE | E: V--/\\/\\/---|-----X----G | M: V----X-----|---/\\/\\/--G typeII - Leads: E (output, relay to SG) M (input, referenced to ground) SB (feed for M, connected to -48V) SG (return for E, galvanically isolated from ground) This interface requires no common ground between the equipment, thus avoiding ground loop noise problems. E-signal is generated toward the PBX by connecting it to SG. M-signal is indicated by the PBX connecting it to SB. While this interface does NOT require a common ground, it does have the tendency to inject noise into the audio paths since it is asymmetrical with respect to current flow between devices. PBX | TIE LINE | E: V--/\\/\\/---|-----X---- | | SG: G----------|---------- | M: ----X-----|---/\\/\\/--G | | SB: ----------|----------V typeIII - Leads: E (output, relay to ground) M (input, referenced to ground) SB (connected to -48V) SG (connected to ground) This interface operates similar to type I with respect to the E-signal. The M-signal, however, is indicated by the PBX connecting it to SB on assertion, and alternately connecting it to SG during inactivity. Unfortunately, a common ground must be shared between the equipment. PBX | TIE LINE | E: V--/\\/\\/---|-----X----G | SG: ----------|----------G + | M: ----------|---/\\/\\/--G X | SB: ----------|----------V typeIV - Leads: E (output, relay to SG) M (input, referenced to -48V) SB (feed for M, connected to ground) SG (return for E, galvanically isolated from ground) This interface is fully symmetrical; it does not require a common ground, does not inject noise into audio paths, and can be connected back to back by swapping E/SG for M/SB. E-signal is indicated to the PBX by connecting it to SG. M-signal is provided by the PBX connecting it to SB. PBX | TIE LINE | E: V--/\\/\\/---|-----X---- | | SG: G----------|---------- | M: ----------|---/\\/\\/--V X | SB: ----------|----------G typeV - Leads: E (output, relay to ground) M (input, referenced to -48V) Type V line equipment indicates E-signal to the PBX by grounding the E-lead. The PBX indicates M-signal by grounding the M-lead. This interface does require a common ground, but does allow back to back connections by swapping E for M. This interface is quasi-symmetric in that while the line is up, current flow is more or less equal between the PBX and line equipment. But noise injection is still a problem. PBX | TIE LINE | E: V--/\\/\\/---|-----X----G | M: G-----X----|---/\\/\\/--V | ")


class _CvaIfEMCfgDialType_Type(InterfaceDialType):
    """Custom type cvaIfEMCfgDialType based on InterfaceDialType"""
    defaultValue = 1


_CvaIfEMCfgDialType_Type.__name__ = "InterfaceDialType"
_CvaIfEMCfgDialType_Object = MibTableColumn
cvaIfEMCfgDialType = _CvaIfEMCfgDialType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 62, 1, 2, 1, 1, 4),
    _CvaIfEMCfgDialType_Type()
)
cvaIfEMCfgDialType.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cvaIfEMCfgDialType.setStatus("current")
if mibBuilder.loadTexts:
    cvaIfEMCfgDialType.setDescription("Specifies the out dialing type of E&M interface. ")


class _CvaIfEMCfgLmrMCap_Type(Integer32):
    """Custom type cvaIfEMCfgLmrMCap based on Integer32"""
    defaultValue = 1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("inact", 1),
          ("audio", 2),
          ("dial", 3))
    )


_CvaIfEMCfgLmrMCap_Type.__name__ = "Integer32"
_CvaIfEMCfgLmrMCap_Object = MibTableColumn
cvaIfEMCfgLmrMCap = _CvaIfEMCfgLmrMCap_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 62, 1, 2, 1, 1, 5),
    _CvaIfEMCfgLmrMCap_Type()
)
cvaIfEMCfgLmrMCap.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cvaIfEMCfgLmrMCap.setStatus("current")
if mibBuilder.loadTexts:
    cvaIfEMCfgLmrMCap.setDescription("The M lead behavior of E&M LMR interface. inact - The m-lead status should be ignored. audio - The m-lead status is used to control generating voice packet. dial - Perform the same audio case except abling to initiate a call when offhook in a idle state. ")


class _CvaIfEMCfgLmrECap_Type(Integer32):
    """Custom type cvaIfEMCfgLmrECap based on Integer32"""
    defaultValue = 4

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(4,
              5,
              6)
        )
    )
    namedValues = NamedValues(
        *(("seize", 4),
          ("voice", 5),
          ("inactive", 6))
    )


_CvaIfEMCfgLmrECap_Type.__name__ = "Integer32"
_CvaIfEMCfgLmrECap_Object = MibTableColumn
cvaIfEMCfgLmrECap = _CvaIfEMCfgLmrECap_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 62, 1, 2, 1, 1, 6),
    _CvaIfEMCfgLmrECap_Type()
)
cvaIfEMCfgLmrECap.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cvaIfEMCfgLmrECap.setStatus("current")
if mibBuilder.loadTexts:
    cvaIfEMCfgLmrECap.setDescription("The E lead behavior of E&M LMR interface. seize - The e-lead used as seize signal voice - The e-lead status is used to indicate voice packet received or not. inactive -- e-lead is inactive. ")


class _CvaIfEMCfgAutoGainControl_Type(TruthValue):
    """Custom type cvaIfEMCfgAutoGainControl based on TruthValue"""
    defaultValue = 2


_CvaIfEMCfgAutoGainControl_Type.__name__ = "TruthValue"
_CvaIfEMCfgAutoGainControl_Object = MibTableColumn
cvaIfEMCfgAutoGainControl = _CvaIfEMCfgAutoGainControl_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 62, 1, 2, 1, 1, 7),
    _CvaIfEMCfgAutoGainControl_Type()
)
cvaIfEMCfgAutoGainControl.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cvaIfEMCfgAutoGainControl.setStatus("current")
if mibBuilder.loadTexts:
    cvaIfEMCfgAutoGainControl.setDescription("This object is used to enabling/disabling automatic gain control(AGC) on this interface. AGC allows DSP to adjust the input voice volume and avoid rapid voice volume change. ")
_CvaIfEMStatusTable_Object = MibTable
cvaIfEMStatusTable = _CvaIfEMStatusTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 62, 1, 2, 2)
)
if mibBuilder.loadTexts:
    cvaIfEMStatusTable.setStatus("current")
if mibBuilder.loadTexts:
    cvaIfEMStatusTable.setDescription("The E&M interface Table. The table contains the status of the E&M tie trunk interface. ")
_CvaIfEMStatusEntry_Object = MibTableRow
cvaIfEMStatusEntry = _CvaIfEMStatusEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 62, 1, 2, 2, 1)
)
if mibBuilder.loadTexts:
    cvaIfEMStatusEntry.setStatus("current")
if mibBuilder.loadTexts:
    cvaIfEMStatusEntry.setDescription("An entry in the status table for each E&M interface. ")
_CvaIfEMInSeizureActive_Type = TruthValue
_CvaIfEMInSeizureActive_Object = MibTableColumn
cvaIfEMInSeizureActive = _CvaIfEMInSeizureActive_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 62, 1, 2, 2, 1, 1),
    _CvaIfEMInSeizureActive_Type()
)
cvaIfEMInSeizureActive.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvaIfEMInSeizureActive.setStatus("current")
if mibBuilder.loadTexts:
    cvaIfEMInSeizureActive.setDescription("This object contains the incoming seizure state of the E&M interface. If the value is true, then the interface has an incoming trunk seizure active; otherwise, it doesn't. ")
_CvaIfEMOutSeizureActive_Type = TruthValue
_CvaIfEMOutSeizureActive_Object = MibTableColumn
cvaIfEMOutSeizureActive = _CvaIfEMOutSeizureActive_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 62, 1, 2, 2, 1, 2),
    _CvaIfEMOutSeizureActive_Type()
)
cvaIfEMOutSeizureActive.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvaIfEMOutSeizureActive.setStatus("current")
if mibBuilder.loadTexts:
    cvaIfEMOutSeizureActive.setDescription("This object contains the outgoing seizure state of the E&M interface. If the value is true, then the interface has an outgoing trunk seizure active; otherwise, it doesn't. ")
_CvaIfEMTimingTable_Object = MibTable
cvaIfEMTimingTable = _CvaIfEMTimingTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 62, 1, 2, 3)
)
if mibBuilder.loadTexts:
    cvaIfEMTimingTable.setStatus("current")
if mibBuilder.loadTexts:
    cvaIfEMTimingTable.setDescription("The E&M tie trunk Timing Parameters table. It contains the configuration of the various E&M signaling protocol timing parameters. ")
_CvaIfEMTimingEntry_Object = MibTableRow
cvaIfEMTimingEntry = _CvaIfEMTimingEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 62, 1, 2, 3, 1)
)
if mibBuilder.loadTexts:
    cvaIfEMTimingEntry.setStatus("current")
if mibBuilder.loadTexts:
    cvaIfEMTimingEntry.setDescription("An entry in the E&M Timing Parameters Table for each E&M interface.")


class _CvaIfEMTimingDigitDuration_Type(Integer32):
    """Custom type cvaIfEMTimingDigitDuration based on Integer32"""
    defaultValue = 100

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(50, 500),
    )


_CvaIfEMTimingDigitDuration_Type.__name__ = "Integer32"
_CvaIfEMTimingDigitDuration_Object = MibTableColumn
cvaIfEMTimingDigitDuration = _CvaIfEMTimingDigitDuration_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 62, 1, 2, 3, 1, 1),
    _CvaIfEMTimingDigitDuration_Type()
)
cvaIfEMTimingDigitDuration.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cvaIfEMTimingDigitDuration.setStatus("current")
if mibBuilder.loadTexts:
    cvaIfEMTimingDigitDuration.setUnits("milliseconds")
if mibBuilder.loadTexts:
    cvaIfEMTimingDigitDuration.setDescription("Outgoing DTMF digit duration in milliseconds. ")


class _CvaIfEMTimingInterDigitDuration_Type(Integer32):
    """Custom type cvaIfEMTimingInterDigitDuration based on Integer32"""
    defaultValue = 100

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(50, 500),
    )


_CvaIfEMTimingInterDigitDuration_Type.__name__ = "Integer32"
_CvaIfEMTimingInterDigitDuration_Object = MibTableColumn
cvaIfEMTimingInterDigitDuration = _CvaIfEMTimingInterDigitDuration_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 62, 1, 2, 3, 1, 2),
    _CvaIfEMTimingInterDigitDuration_Type()
)
cvaIfEMTimingInterDigitDuration.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cvaIfEMTimingInterDigitDuration.setStatus("current")
if mibBuilder.loadTexts:
    cvaIfEMTimingInterDigitDuration.setUnits("milliseconds")
if mibBuilder.loadTexts:
    cvaIfEMTimingInterDigitDuration.setDescription("Outgoing DTMF inter-digit duration in milliseconds. ")


class _CvaIfEMTimingPulseRate_Type(Integer32):
    """Custom type cvaIfEMTimingPulseRate based on Integer32"""
    defaultValue = 10

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(10, 20),
    )


_CvaIfEMTimingPulseRate_Type.__name__ = "Integer32"
_CvaIfEMTimingPulseRate_Object = MibTableColumn
cvaIfEMTimingPulseRate = _CvaIfEMTimingPulseRate_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 62, 1, 2, 3, 1, 3),
    _CvaIfEMTimingPulseRate_Type()
)
cvaIfEMTimingPulseRate.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cvaIfEMTimingPulseRate.setStatus("current")
if mibBuilder.loadTexts:
    cvaIfEMTimingPulseRate.setUnits("pulses per second")
if mibBuilder.loadTexts:
    cvaIfEMTimingPulseRate.setDescription("Outgoing pulse dialing rate in pulses per second (pps). ")


class _CvaIfEMTimingPulseInterDigitDuration_Type(Integer32):
    """Custom type cvaIfEMTimingPulseInterDigitDuration based on Integer32"""
    defaultValue = 750

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(100, 1000),
    )


_CvaIfEMTimingPulseInterDigitDuration_Type.__name__ = "Integer32"
_CvaIfEMTimingPulseInterDigitDuration_Object = MibTableColumn
cvaIfEMTimingPulseInterDigitDuration = _CvaIfEMTimingPulseInterDigitDuration_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 62, 1, 2, 3, 1, 4),
    _CvaIfEMTimingPulseInterDigitDuration_Type()
)
cvaIfEMTimingPulseInterDigitDuration.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cvaIfEMTimingPulseInterDigitDuration.setStatus("current")
if mibBuilder.loadTexts:
    cvaIfEMTimingPulseInterDigitDuration.setUnits("milliseconds")
if mibBuilder.loadTexts:
    cvaIfEMTimingPulseInterDigitDuration.setDescription("Outgoing Pulse dialing inter-digit timing in milliseconds. ")


class _CvaIfEMTimingClearWaitDuration_Type(Integer32):
    """Custom type cvaIfEMTimingClearWaitDuration based on Integer32"""
    defaultValue = 400

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(200, 2000),
    )


_CvaIfEMTimingClearWaitDuration_Type.__name__ = "Integer32"
_CvaIfEMTimingClearWaitDuration_Object = MibTableColumn
cvaIfEMTimingClearWaitDuration = _CvaIfEMTimingClearWaitDuration_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 62, 1, 2, 3, 1, 5),
    _CvaIfEMTimingClearWaitDuration_Type()
)
cvaIfEMTimingClearWaitDuration.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cvaIfEMTimingClearWaitDuration.setStatus("current")
if mibBuilder.loadTexts:
    cvaIfEMTimingClearWaitDuration.setUnits("milliseconds")
if mibBuilder.loadTexts:
    cvaIfEMTimingClearWaitDuration.setDescription("Time of Inactive seizure signal to declare call cleared. ")


class _CvaIfEMTimingMaxWinkWaitDuration_Type(Integer32):
    """Custom type cvaIfEMTimingMaxWinkWaitDuration based on Integer32"""
    defaultValue = 200

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(100, 5000),
    )


_CvaIfEMTimingMaxWinkWaitDuration_Type.__name__ = "Integer32"
_CvaIfEMTimingMaxWinkWaitDuration_Object = MibTableColumn
cvaIfEMTimingMaxWinkWaitDuration = _CvaIfEMTimingMaxWinkWaitDuration_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 62, 1, 2, 3, 1, 6),
    _CvaIfEMTimingMaxWinkWaitDuration_Type()
)
cvaIfEMTimingMaxWinkWaitDuration.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cvaIfEMTimingMaxWinkWaitDuration.setStatus("current")
if mibBuilder.loadTexts:
    cvaIfEMTimingMaxWinkWaitDuration.setUnits("milliseconds")
if mibBuilder.loadTexts:
    cvaIfEMTimingMaxWinkWaitDuration.setDescription("Maximum time to wait from the outgoing seizure of the line to the time of sending out a wink-pulse. ")


class _CvaIfEMTimingMaxWinkDuration_Type(Integer32):
    """Custom type cvaIfEMTimingMaxWinkDuration based on Integer32"""
    defaultValue = 200

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(100, 3000),
    )


_CvaIfEMTimingMaxWinkDuration_Type.__name__ = "Integer32"
_CvaIfEMTimingMaxWinkDuration_Object = MibTableColumn
cvaIfEMTimingMaxWinkDuration = _CvaIfEMTimingMaxWinkDuration_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 62, 1, 2, 3, 1, 7),
    _CvaIfEMTimingMaxWinkDuration_Type()
)
cvaIfEMTimingMaxWinkDuration.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cvaIfEMTimingMaxWinkDuration.setStatus("current")
if mibBuilder.loadTexts:
    cvaIfEMTimingMaxWinkDuration.setUnits("milliseconds")
if mibBuilder.loadTexts:
    cvaIfEMTimingMaxWinkDuration.setDescription("Maximum outgoing wink duration (between the wink-pulse leading edge and trailing edge) for wink start signaling. ")


class _CvaIfEMTimingDelayStart_Type(Integer32):
    """Custom type cvaIfEMTimingDelayStart based on Integer32"""
    defaultValue = 300

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(20, 2000),
    )


_CvaIfEMTimingDelayStart_Type.__name__ = "Integer32"
_CvaIfEMTimingDelayStart_Object = MibTableColumn
cvaIfEMTimingDelayStart = _CvaIfEMTimingDelayStart_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 62, 1, 2, 3, 1, 8),
    _CvaIfEMTimingDelayStart_Type()
)
cvaIfEMTimingDelayStart.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cvaIfEMTimingDelayStart.setStatus("current")
if mibBuilder.loadTexts:
    cvaIfEMTimingDelayStart.setUnits("milliseconds")
if mibBuilder.loadTexts:
    cvaIfEMTimingDelayStart.setDescription("Minimum time to wait from outgoing seizure to out-dialing digits for delay start signaling. ")


class _CvaIfEMTimingMaxDelayDuration_Type(Integer32):
    """Custom type cvaIfEMTimingMaxDelayDuration based on Integer32"""
    defaultValue = 2000

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(100, 5000),
    )


_CvaIfEMTimingMaxDelayDuration_Type.__name__ = "Integer32"
_CvaIfEMTimingMaxDelayDuration_Object = MibTableColumn
cvaIfEMTimingMaxDelayDuration = _CvaIfEMTimingMaxDelayDuration_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 62, 1, 2, 3, 1, 9),
    _CvaIfEMTimingMaxDelayDuration_Type()
)
cvaIfEMTimingMaxDelayDuration.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cvaIfEMTimingMaxDelayDuration.setStatus("current")
if mibBuilder.loadTexts:
    cvaIfEMTimingMaxDelayDuration.setUnits("milliseconds")
if mibBuilder.loadTexts:
    cvaIfEMTimingMaxDelayDuration.setDescription("Maximum time to wait from outgoing seizure to out-dialing digits. If the far end does not allow to send digits after the duration specified in the object, a reorder tone will be sent to the calling party. ")


class _CvaIfEMTimingMinDelayPulseWidth_Type(Integer32):
    """Custom type cvaIfEMTimingMinDelayPulseWidth based on Integer32"""
    defaultValue = 140

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 0),
        ValueRangeConstraint(140, 5000),
    )


_CvaIfEMTimingMinDelayPulseWidth_Type.__name__ = "Integer32"
_CvaIfEMTimingMinDelayPulseWidth_Object = MibTableColumn
cvaIfEMTimingMinDelayPulseWidth = _CvaIfEMTimingMinDelayPulseWidth_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 62, 1, 2, 3, 1, 10),
    _CvaIfEMTimingMinDelayPulseWidth_Type()
)
cvaIfEMTimingMinDelayPulseWidth.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cvaIfEMTimingMinDelayPulseWidth.setStatus("current")
if mibBuilder.loadTexts:
    cvaIfEMTimingMinDelayPulseWidth.setUnits("milliseconds")
if mibBuilder.loadTexts:
    cvaIfEMTimingMinDelayPulseWidth.setDescription("Minimum delay-dial pulse duration for incoming call. If the value of this object is 0, then no delay-dial is sent to the far end for the incoming call. ")


class _CvaIfEMTimingVoiceHangover_Type(Integer32):
    """Custom type cvaIfEMTimingVoiceHangover based on Integer32"""
    defaultValue = 250

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 10000),
    )


_CvaIfEMTimingVoiceHangover_Type.__name__ = "Integer32"
_CvaIfEMTimingVoiceHangover_Object = MibTableColumn
cvaIfEMTimingVoiceHangover = _CvaIfEMTimingVoiceHangover_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 62, 1, 2, 3, 1, 11),
    _CvaIfEMTimingVoiceHangover_Type()
)
cvaIfEMTimingVoiceHangover.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cvaIfEMTimingVoiceHangover.setStatus("current")
if mibBuilder.loadTexts:
    cvaIfEMTimingVoiceHangover.setUnits("milliseconds")
if mibBuilder.loadTexts:
    cvaIfEMTimingVoiceHangover.setDescription("The hangover time used to determine the casethere is no more voice packet arrived. ")


class _CvaIfEMTimeoutLmrTeardown_Type(Integer32):
    """Custom type cvaIfEMTimeoutLmrTeardown based on Integer32"""
    defaultValue = 1800

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(-1, -1),
        ValueRangeConstraint(5, 60000),
    )


_CvaIfEMTimeoutLmrTeardown_Type.__name__ = "Integer32"
_CvaIfEMTimeoutLmrTeardown_Object = MibTableColumn
cvaIfEMTimeoutLmrTeardown = _CvaIfEMTimeoutLmrTeardown_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 62, 1, 2, 3, 1, 12),
    _CvaIfEMTimeoutLmrTeardown_Type()
)
cvaIfEMTimeoutLmrTeardown.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cvaIfEMTimeoutLmrTeardown.setStatus("current")
if mibBuilder.loadTexts:
    cvaIfEMTimeoutLmrTeardown.setUnits("seconds")
if mibBuilder.loadTexts:
    cvaIfEMTimeoutLmrTeardown.setDescription("LMR port tear down timeout. This object is relevant to the waiting time of teardown call on LMR port. if the value of this object is '-1', then the timeout is disable. ")


class _CvaIfEMTimeoutPttXmt_Type(Integer32):
    """Custom type cvaIfEMTimeoutPttXmt based on Integer32"""
    defaultValue = 0

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 30),
    )


_CvaIfEMTimeoutPttXmt_Type.__name__ = "Integer32"
_CvaIfEMTimeoutPttXmt_Object = MibTableColumn
cvaIfEMTimeoutPttXmt = _CvaIfEMTimeoutPttXmt_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 62, 1, 2, 3, 1, 13),
    _CvaIfEMTimeoutPttXmt_Type()
)
cvaIfEMTimeoutPttXmt.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cvaIfEMTimeoutPttXmt.setStatus("current")
if mibBuilder.loadTexts:
    cvaIfEMTimeoutPttXmt.setUnits("minutes")
if mibBuilder.loadTexts:
    cvaIfEMTimeoutPttXmt.setDescription("This object signifies LMR port maxinum transmit time. This object is relevant to how long LMR port can continue transmit voice packet without pause. ")


class _CvaIfEMTimeoutPttRcv_Type(Integer32):
    """Custom type cvaIfEMTimeoutPttRcv based on Integer32"""
    defaultValue = 0

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 30),
    )


_CvaIfEMTimeoutPttRcv_Type.__name__ = "Integer32"
_CvaIfEMTimeoutPttRcv_Object = MibTableColumn
cvaIfEMTimeoutPttRcv = _CvaIfEMTimeoutPttRcv_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 62, 1, 2, 3, 1, 14),
    _CvaIfEMTimeoutPttRcv_Type()
)
cvaIfEMTimeoutPttRcv.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cvaIfEMTimeoutPttRcv.setStatus("current")
if mibBuilder.loadTexts:
    cvaIfEMTimeoutPttRcv.setUnits("minutes")
if mibBuilder.loadTexts:
    cvaIfEMTimeoutPttRcv.setDescription("This object signifies LMR port maxinum receive time. This object is relevant to how long LMR port can continue receive voice packet without pause. ")


class _CvaIfEMTimingDelayVoice_Type(Integer32):
    """Custom type cvaIfEMTimingDelayVoice based on Integer32"""
    defaultValue = 0

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 1500),
    )


_CvaIfEMTimingDelayVoice_Type.__name__ = "Integer32"
_CvaIfEMTimingDelayVoice_Object = MibTableColumn
cvaIfEMTimingDelayVoice = _CvaIfEMTimingDelayVoice_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 62, 1, 2, 3, 1, 15),
    _CvaIfEMTimingDelayVoice_Type()
)
cvaIfEMTimingDelayVoice.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cvaIfEMTimingDelayVoice.setStatus("current")
if mibBuilder.loadTexts:
    cvaIfEMTimingDelayVoice.setUnits("milliseconds")
if mibBuilder.loadTexts:
    cvaIfEMTimingDelayVoice.setDescription("This object is relevant to how long DSP will delay sending the voice packet to the LMR port. ")
_CvaIfFXOObjects_ObjectIdentity = ObjectIdentity
cvaIfFXOObjects = _CvaIfFXOObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 62, 1, 3)
)
_CvaIfFXOCfgTable_Object = MibTable
cvaIfFXOCfgTable = _CvaIfFXOCfgTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 62, 1, 3, 1)
)
if mibBuilder.loadTexts:
    cvaIfFXOCfgTable.setStatus("current")
if mibBuilder.loadTexts:
    cvaIfFXOCfgTable.setDescription("The FXO standard configuration table. It contains FXO configuration parameters, one entry per FXO interface. The configuration information of this table is set by hardware with its default setting or CLI during the hardware installation time. ")
_CvaIfFXOCfgEntry_Object = MibTableRow
cvaIfFXOCfgEntry = _CvaIfFXOCfgEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 62, 1, 3, 1, 1)
)
cvaIfFXOCfgEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    cvaIfFXOCfgEntry.setStatus("current")
if mibBuilder.loadTexts:
    cvaIfFXOCfgEntry.setDescription("An entry in the standard configuration table for each FXO interface.")


class _CvaIfFXOCfgSignalType_Type(Integer32):
    """Custom type cvaIfFXOCfgSignalType based on Integer32"""
    defaultValue = 1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("fxoLoopStart", 1),
          ("fxoGroundStart", 2),
          ("fxoCama", 3))
    )


_CvaIfFXOCfgSignalType_Type.__name__ = "Integer32"
_CvaIfFXOCfgSignalType_Object = MibTableColumn
cvaIfFXOCfgSignalType = _CvaIfFXOCfgSignalType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 62, 1, 3, 1, 1, 1),
    _CvaIfFXOCfgSignalType_Type()
)
cvaIfFXOCfgSignalType.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cvaIfFXOCfgSignalType.setStatus("current")
if mibBuilder.loadTexts:
    cvaIfFXOCfgSignalType.setDescription("the signaling type of FXO interface. fxoLoopStart - loop start. fxoGroundStart - ground start. fxoCama - cama. ")


class _CvaIfFXOCfgNumberRings_Type(Integer32):
    """Custom type cvaIfFXOCfgNumberRings based on Integer32"""
    defaultValue = 1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 10),
    )


_CvaIfFXOCfgNumberRings_Type.__name__ = "Integer32"
_CvaIfFXOCfgNumberRings_Object = MibTableColumn
cvaIfFXOCfgNumberRings = _CvaIfFXOCfgNumberRings_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 62, 1, 3, 1, 1, 2),
    _CvaIfFXOCfgNumberRings_Type()
)
cvaIfFXOCfgNumberRings.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cvaIfFXOCfgNumberRings.setStatus("current")
if mibBuilder.loadTexts:
    cvaIfFXOCfgNumberRings.setUnits("rings")
if mibBuilder.loadTexts:
    cvaIfFXOCfgNumberRings.setDescription("The number of rings detected before closing loop. ")


class _CvaIfFXOCfgSupDisconnect_Type(TruthValue):
    """Custom type cvaIfFXOCfgSupDisconnect based on TruthValue"""
    defaultValue = 1


_CvaIfFXOCfgSupDisconnect_Type.__name__ = "TruthValue"
_CvaIfFXOCfgSupDisconnect_Object = MibTableColumn
cvaIfFXOCfgSupDisconnect = _CvaIfFXOCfgSupDisconnect_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 62, 1, 3, 1, 1, 3),
    _CvaIfFXOCfgSupDisconnect_Type()
)
cvaIfFXOCfgSupDisconnect.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cvaIfFXOCfgSupDisconnect.setStatus("deprecated")
if mibBuilder.loadTexts:
    cvaIfFXOCfgSupDisconnect.setDescription(" Specifies whether a supervisory disconnect signal (CPC) will be presented to the interface when the connected party at the interface hangs up. ")


class _CvaIfFXOCfgDialType_Type(InterfaceDialType):
    """Custom type cvaIfFXOCfgDialType based on InterfaceDialType"""
    defaultValue = 1


_CvaIfFXOCfgDialType_Type.__name__ = "InterfaceDialType"
_CvaIfFXOCfgDialType_Object = MibTableColumn
cvaIfFXOCfgDialType = _CvaIfFXOCfgDialType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 62, 1, 3, 1, 1, 4),
    _CvaIfFXOCfgDialType_Type()
)
cvaIfFXOCfgDialType.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cvaIfFXOCfgDialType.setStatus("current")
if mibBuilder.loadTexts:
    cvaIfFXOCfgDialType.setDescription("Specifies the out dialing type of FXO interface. ")


class _CvaIfFXOCfgSupDisconnect2_Type(Integer32):
    """Custom type cvaIfFXOCfgSupDisconnect2 based on Integer32"""
    defaultValue = 0

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(0,
              1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("signal", 0),
          ("anytone", 1),
          ("dualtoneMidcall", 2),
          ("dualtonePreconnect", 3))
    )


_CvaIfFXOCfgSupDisconnect2_Type.__name__ = "Integer32"
_CvaIfFXOCfgSupDisconnect2_Object = MibTableColumn
cvaIfFXOCfgSupDisconnect2 = _CvaIfFXOCfgSupDisconnect2_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 62, 1, 3, 1, 1, 5),
    _CvaIfFXOCfgSupDisconnect2_Type()
)
cvaIfFXOCfgSupDisconnect2.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cvaIfFXOCfgSupDisconnect2.setStatus("current")
if mibBuilder.loadTexts:
    cvaIfFXOCfgSupDisconnect2.setDescription(" Specifies the type of supervisory disconnect signal (CPC) to be presented to the interface when the connected party at the interface hangs up. signal - power denial recognition anytone - tone detection of all call progressing tones dualtoneMidcall - tone detection to operate throughout the call duration dualtonePreconnect - tone detection to operate only during call setup ")
_CvaIfFXOStatusTable_Object = MibTable
cvaIfFXOStatusTable = _CvaIfFXOStatusTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 62, 1, 3, 2)
)
if mibBuilder.loadTexts:
    cvaIfFXOStatusTable.setStatus("current")
if mibBuilder.loadTexts:
    cvaIfFXOStatusTable.setDescription("The Foreign Exchange Office (FXO) interface Status Table. It contains hook status, ring detection and other states of the interface. ")
_CvaIfFXOStatusEntry_Object = MibTableRow
cvaIfFXOStatusEntry = _CvaIfFXOStatusEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 62, 1, 3, 2, 1)
)
if mibBuilder.loadTexts:
    cvaIfFXOStatusEntry.setStatus("current")
if mibBuilder.loadTexts:
    cvaIfFXOStatusEntry.setDescription("An entry in the status table for each FXO interface. ")


class _CvaIfFXOHookStatus_Type(Integer32):
    """Custom type cvaIfFXOHookStatus based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("onHook", 1),
          ("offHook", 2),
          ("trunked", 3))
    )


_CvaIfFXOHookStatus_Type.__name__ = "Integer32"
_CvaIfFXOHookStatus_Object = MibTableColumn
cvaIfFXOHookStatus = _CvaIfFXOHookStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 62, 1, 3, 2, 1, 1),
    _CvaIfFXOHookStatus_Type()
)
cvaIfFXOHookStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvaIfFXOHookStatus.setStatus("current")
if mibBuilder.loadTexts:
    cvaIfFXOHookStatus.setDescription("This object contains the hook status of FXO interface. onHook - Present the onHook to the connected equipment. offHook - Present the offHook to the connected equipment. trunked - Present the trunk to the connected equipment. ")
_CvaIfFXORingDetect_Type = TruthValue
_CvaIfFXORingDetect_Object = MibTableColumn
cvaIfFXORingDetect = _CvaIfFXORingDetect_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 62, 1, 3, 2, 1, 2),
    _CvaIfFXORingDetect_Type()
)
cvaIfFXORingDetect.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvaIfFXORingDetect.setStatus("current")
if mibBuilder.loadTexts:
    cvaIfFXORingDetect.setDescription("This object contains the ring detect indication. If the value is true, then the interface detects ring from PBX or CO; otherwise, it doesn't.")
_CvaIfFXORingGround_Type = TruthValue
_CvaIfFXORingGround_Object = MibTableColumn
cvaIfFXORingGround = _CvaIfFXORingGround_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 62, 1, 3, 2, 1, 3),
    _CvaIfFXORingGround_Type()
)
cvaIfFXORingGround.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvaIfFXORingGround.setStatus("current")
if mibBuilder.loadTexts:
    cvaIfFXORingGround.setDescription("This object contains the incoming ring ground indication. It is only valid when the cvaIfFXOCfgSignalType is fxoGroundStart. If the object is true, then the interface is presenting a ring ground to the connected equipment; otherwise, it doesn't. ")
_CvaIfFXOTipGround_Type = TruthValue
_CvaIfFXOTipGround_Object = MibTableColumn
cvaIfFXOTipGround = _CvaIfFXOTipGround_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 62, 1, 3, 2, 1, 4),
    _CvaIfFXOTipGround_Type()
)
cvaIfFXOTipGround.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvaIfFXOTipGround.setStatus("current")
if mibBuilder.loadTexts:
    cvaIfFXOTipGround.setDescription("This object contains the incoming tip ground indication. It is only valid when the cvaIfFXOCfgSignalType is fxoGroundStart. If the object is true, then the interface is detecting a tip ground at the interface; otherwise, it doesn't. ")
_CvaIfFXOTimingTable_Object = MibTable
cvaIfFXOTimingTable = _CvaIfFXOTimingTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 62, 1, 3, 3)
)
if mibBuilder.loadTexts:
    cvaIfFXOTimingTable.setStatus("current")
if mibBuilder.loadTexts:
    cvaIfFXOTimingTable.setDescription("The FXO interface Timing Parameters table. It contains the configuration of the various FXO signaling protocol timing parameters. ")
_CvaIfFXOTimingEntry_Object = MibTableRow
cvaIfFXOTimingEntry = _CvaIfFXOTimingEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 62, 1, 3, 3, 1)
)
if mibBuilder.loadTexts:
    cvaIfFXOTimingEntry.setStatus("current")
if mibBuilder.loadTexts:
    cvaIfFXOTimingEntry.setDescription("An entry in the FXO Timing Parameters Table for each FXO interface.")


class _CvaIfFXOTimingDigitDuration_Type(Integer32):
    """Custom type cvaIfFXOTimingDigitDuration based on Integer32"""
    defaultValue = 100

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(50, 500),
    )


_CvaIfFXOTimingDigitDuration_Type.__name__ = "Integer32"
_CvaIfFXOTimingDigitDuration_Object = MibTableColumn
cvaIfFXOTimingDigitDuration = _CvaIfFXOTimingDigitDuration_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 62, 1, 3, 3, 1, 1),
    _CvaIfFXOTimingDigitDuration_Type()
)
cvaIfFXOTimingDigitDuration.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cvaIfFXOTimingDigitDuration.setStatus("current")
if mibBuilder.loadTexts:
    cvaIfFXOTimingDigitDuration.setUnits("milliseconds")
if mibBuilder.loadTexts:
    cvaIfFXOTimingDigitDuration.setDescription("Outgoing DTMF digit duration in milliseconds. ")


class _CvaIfFXOTimingInterDigitDuration_Type(Integer32):
    """Custom type cvaIfFXOTimingInterDigitDuration based on Integer32"""
    defaultValue = 100

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(50, 500),
    )


_CvaIfFXOTimingInterDigitDuration_Type.__name__ = "Integer32"
_CvaIfFXOTimingInterDigitDuration_Object = MibTableColumn
cvaIfFXOTimingInterDigitDuration = _CvaIfFXOTimingInterDigitDuration_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 62, 1, 3, 3, 1, 2),
    _CvaIfFXOTimingInterDigitDuration_Type()
)
cvaIfFXOTimingInterDigitDuration.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cvaIfFXOTimingInterDigitDuration.setStatus("current")
if mibBuilder.loadTexts:
    cvaIfFXOTimingInterDigitDuration.setUnits("milliseconds")
if mibBuilder.loadTexts:
    cvaIfFXOTimingInterDigitDuration.setDescription("Outgoing DTMF inter-digit duration in milliseconds. ")


class _CvaIfFXOTimingPulseRate_Type(Integer32):
    """Custom type cvaIfFXOTimingPulseRate based on Integer32"""
    defaultValue = 10

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(10, 20),
    )


_CvaIfFXOTimingPulseRate_Type.__name__ = "Integer32"
_CvaIfFXOTimingPulseRate_Object = MibTableColumn
cvaIfFXOTimingPulseRate = _CvaIfFXOTimingPulseRate_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 62, 1, 3, 3, 1, 3),
    _CvaIfFXOTimingPulseRate_Type()
)
cvaIfFXOTimingPulseRate.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cvaIfFXOTimingPulseRate.setStatus("current")
if mibBuilder.loadTexts:
    cvaIfFXOTimingPulseRate.setUnits("pulses per second")
if mibBuilder.loadTexts:
    cvaIfFXOTimingPulseRate.setDescription("Outgoing pulse dialing rate in pulses per second (pps). ")


class _CvaIfFXOTimingPulseInterDigitDuration_Type(Integer32):
    """Custom type cvaIfFXOTimingPulseInterDigitDuration based on Integer32"""
    defaultValue = 500

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(100, 1000),
    )


_CvaIfFXOTimingPulseInterDigitDuration_Type.__name__ = "Integer32"
_CvaIfFXOTimingPulseInterDigitDuration_Object = MibTableColumn
cvaIfFXOTimingPulseInterDigitDuration = _CvaIfFXOTimingPulseInterDigitDuration_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 62, 1, 3, 3, 1, 4),
    _CvaIfFXOTimingPulseInterDigitDuration_Type()
)
cvaIfFXOTimingPulseInterDigitDuration.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cvaIfFXOTimingPulseInterDigitDuration.setStatus("current")
if mibBuilder.loadTexts:
    cvaIfFXOTimingPulseInterDigitDuration.setUnits("milliseconds")
if mibBuilder.loadTexts:
    cvaIfFXOTimingPulseInterDigitDuration.setDescription("Outgoing pulse dialing inter-digit timing in milliseconds. ")
_CvaIfFXSObjects_ObjectIdentity = ObjectIdentity
cvaIfFXSObjects = _CvaIfFXSObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 62, 1, 4)
)
_CvaIfFXSCfgTable_Object = MibTable
cvaIfFXSCfgTable = _CvaIfFXSCfgTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 62, 1, 4, 1)
)
if mibBuilder.loadTexts:
    cvaIfFXSCfgTable.setStatus("current")
if mibBuilder.loadTexts:
    cvaIfFXSCfgTable.setDescription("The FXS standard configuration table. It contains FXS configuration parameters, one entry per FXS interface. The configuration information of this table is set by hardware with its default setting or CLI during the hardware installation time. ")
_CvaIfFXSCfgEntry_Object = MibTableRow
cvaIfFXSCfgEntry = _CvaIfFXSCfgEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 62, 1, 4, 1, 1)
)
cvaIfFXSCfgEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    cvaIfFXSCfgEntry.setStatus("current")
if mibBuilder.loadTexts:
    cvaIfFXSCfgEntry.setDescription("An entry in the standard configuration table for each FXS interface.")


class _CvaIfFXSCfgSignalType_Type(Integer32):
    """Custom type cvaIfFXSCfgSignalType based on Integer32"""
    defaultValue = 1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("fxsLoopStart", 1),
          ("fxsGroundStart", 2))
    )


_CvaIfFXSCfgSignalType_Type.__name__ = "Integer32"
_CvaIfFXSCfgSignalType_Object = MibTableColumn
cvaIfFXSCfgSignalType = _CvaIfFXSCfgSignalType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 62, 1, 4, 1, 1, 1),
    _CvaIfFXSCfgSignalType_Type()
)
cvaIfFXSCfgSignalType.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cvaIfFXSCfgSignalType.setStatus("current")
if mibBuilder.loadTexts:
    cvaIfFXSCfgSignalType.setDescription("the signaling type of FXS interface. fxsLoopStart - loop start. fxsGroundStart - ground start. ")


class _CvaIfFXSRingFrequency_Type(Integer32):
    """Custom type cvaIfFXSRingFrequency based on Integer32"""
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
        *(("ringFrequency25", 1),
          ("ringFrequency50", 2),
          ("ringFrequency20", 3),
          ("ringFrequency30", 4))
    )


_CvaIfFXSRingFrequency_Type.__name__ = "Integer32"
_CvaIfFXSRingFrequency_Object = MibTableColumn
cvaIfFXSRingFrequency = _CvaIfFXSRingFrequency_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 62, 1, 4, 1, 1, 2),
    _CvaIfFXSRingFrequency_Type()
)
cvaIfFXSRingFrequency.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cvaIfFXSRingFrequency.setStatus("current")
if mibBuilder.loadTexts:
    cvaIfFXSRingFrequency.setDescription("the ring frequency to be used in the FXS interface. ringFrequency25 - ring frequency 25 Hertz. ringFrequency50 - ring frequency 50 Hertz. ringFrequency20 - ring frequency 20 Hertz. ringFrequency30 - ring frequency 30 Hertz. ")
_CvaIfFXSStatusTable_Object = MibTable
cvaIfFXSStatusTable = _CvaIfFXSStatusTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 62, 1, 4, 2)
)
if mibBuilder.loadTexts:
    cvaIfFXSStatusTable.setStatus("current")
if mibBuilder.loadTexts:
    cvaIfFXSStatusTable.setDescription("The Foreign Exchange Station (FXS) interface Status Table. It contains hook status, ring active and other states of the interface. ")
_CvaIfFXSStatusEntry_Object = MibTableRow
cvaIfFXSStatusEntry = _CvaIfFXSStatusEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 62, 1, 4, 2, 1)
)
if mibBuilder.loadTexts:
    cvaIfFXSStatusEntry.setStatus("current")
if mibBuilder.loadTexts:
    cvaIfFXSStatusEntry.setDescription("An entry in the status table for each FXS interface. ")


class _CvaIfFXSHookStatus_Type(Integer32):
    """Custom type cvaIfFXSHookStatus based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("onHook", 1),
          ("offHook", 2),
          ("trunked", 3))
    )


_CvaIfFXSHookStatus_Type.__name__ = "Integer32"
_CvaIfFXSHookStatus_Object = MibTableColumn
cvaIfFXSHookStatus = _CvaIfFXSHookStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 62, 1, 4, 2, 1, 1),
    _CvaIfFXSHookStatus_Type()
)
cvaIfFXSHookStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvaIfFXSHookStatus.setStatus("current")
if mibBuilder.loadTexts:
    cvaIfFXSHookStatus.setDescription("This object contains the hook status of FXS interface. onHook - the connected equipment(e.g., phone) is onHook. offHook - the connected equipment is offHook. trunked - the connected equipment is trunked. ")
_CvaIfFXSRingActive_Type = TruthValue
_CvaIfFXSRingActive_Object = MibTableColumn
cvaIfFXSRingActive = _CvaIfFXSRingActive_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 62, 1, 4, 2, 1, 2),
    _CvaIfFXSRingActive_Type()
)
cvaIfFXSRingActive.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvaIfFXSRingActive.setStatus("current")
if mibBuilder.loadTexts:
    cvaIfFXSRingActive.setDescription("This object contains the outgoing ring active indication. If the object value is true, then the interface is currently generating ring out to the Key Telephone System (KTS) or Plain Old Telephone (POT); otherwise, it doesn't. ")
_CvaIfFXSRingGround_Type = TruthValue
_CvaIfFXSRingGround_Object = MibTableColumn
cvaIfFXSRingGround = _CvaIfFXSRingGround_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 62, 1, 4, 2, 1, 3),
    _CvaIfFXSRingGround_Type()
)
cvaIfFXSRingGround.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvaIfFXSRingGround.setStatus("current")
if mibBuilder.loadTexts:
    cvaIfFXSRingGround.setDescription("This object contains the incoming ring ground indication. It is only valid when the cvaIfFXSCfgSignalType is fxsGroundStart. If the object is true, then the interface is presenting a ring ground to the connected equipment; otherwise, it doesn't. ")
_CvaIfFXSTipGround_Type = TruthValue
_CvaIfFXSTipGround_Object = MibTableColumn
cvaIfFXSTipGround = _CvaIfFXSTipGround_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 62, 1, 4, 2, 1, 4),
    _CvaIfFXSTipGround_Type()
)
cvaIfFXSTipGround.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvaIfFXSTipGround.setStatus("current")
if mibBuilder.loadTexts:
    cvaIfFXSTipGround.setDescription("This object contains the incoming tip ground indication. It is only valid when the cvaIfFXSCfgSignalType is fxsGroundStart. If the object is true, then the interface is detecting a tip ground at the interface; otherwise, it doesn't. ")
_CvaIfFXSTimingTable_Object = MibTable
cvaIfFXSTimingTable = _CvaIfFXSTimingTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 62, 1, 4, 3)
)
if mibBuilder.loadTexts:
    cvaIfFXSTimingTable.setStatus("current")
if mibBuilder.loadTexts:
    cvaIfFXSTimingTable.setDescription("The FXS interface Timing Parameters table. It contains the configuration of the various FXS signaling protocol timing parameters. ")
_CvaIfFXSTimingEntry_Object = MibTableRow
cvaIfFXSTimingEntry = _CvaIfFXSTimingEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 62, 1, 4, 3, 1)
)
if mibBuilder.loadTexts:
    cvaIfFXSTimingEntry.setStatus("current")
if mibBuilder.loadTexts:
    cvaIfFXSTimingEntry.setDescription("An entry in the FXS Timing Parameters Table for each FXS interface.")


class _CvaIfFXSTimingDigitDuration_Type(Integer32):
    """Custom type cvaIfFXSTimingDigitDuration based on Integer32"""
    defaultValue = 100

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(50, 500),
    )


_CvaIfFXSTimingDigitDuration_Type.__name__ = "Integer32"
_CvaIfFXSTimingDigitDuration_Object = MibTableColumn
cvaIfFXSTimingDigitDuration = _CvaIfFXSTimingDigitDuration_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 62, 1, 4, 3, 1, 1),
    _CvaIfFXSTimingDigitDuration_Type()
)
cvaIfFXSTimingDigitDuration.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cvaIfFXSTimingDigitDuration.setStatus("current")
if mibBuilder.loadTexts:
    cvaIfFXSTimingDigitDuration.setUnits("milliseconds")
if mibBuilder.loadTexts:
    cvaIfFXSTimingDigitDuration.setDescription("Outgoing DTMF digit duration in milliseconds. ")


class _CvaIfFXSTimingInterDigitDuration_Type(Integer32):
    """Custom type cvaIfFXSTimingInterDigitDuration based on Integer32"""
    defaultValue = 100

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(50, 500),
    )


_CvaIfFXSTimingInterDigitDuration_Type.__name__ = "Integer32"
_CvaIfFXSTimingInterDigitDuration_Object = MibTableColumn
cvaIfFXSTimingInterDigitDuration = _CvaIfFXSTimingInterDigitDuration_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 62, 1, 4, 3, 1, 2),
    _CvaIfFXSTimingInterDigitDuration_Type()
)
cvaIfFXSTimingInterDigitDuration.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cvaIfFXSTimingInterDigitDuration.setStatus("current")
if mibBuilder.loadTexts:
    cvaIfFXSTimingInterDigitDuration.setUnits("milliseconds")
if mibBuilder.loadTexts:
    cvaIfFXSTimingInterDigitDuration.setDescription("Outgoing DTMF inter-digit duration in milliseconds. ")
_CvaIfMIBConformance_ObjectIdentity = ObjectIdentity
cvaIfMIBConformance = _CvaIfMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 62, 3)
)
_CvaIfMIBCompliances_ObjectIdentity = ObjectIdentity
cvaIfMIBCompliances = _CvaIfMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 62, 3, 1)
)
_CvaIfMIBGroups_ObjectIdentity = ObjectIdentity
cvaIfMIBGroups = _CvaIfMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 62, 3, 2)
)
cvaIfCfgEntry.registerAugmentions(
    ("CISCO-VOICE-ANALOG-IF-MIB",
     "cvaIfStatusEntry")
)
cvaIfStatusEntry.setIndexNames(*cvaIfCfgEntry.getIndexNames())
cvaIfEMCfgEntry.registerAugmentions(
    ("CISCO-VOICE-ANALOG-IF-MIB",
     "cvaIfEMStatusEntry")
)
cvaIfEMStatusEntry.setIndexNames(*cvaIfEMCfgEntry.getIndexNames())
cvaIfEMCfgEntry.registerAugmentions(
    ("CISCO-VOICE-ANALOG-IF-MIB",
     "cvaIfEMTimingEntry")
)
cvaIfEMTimingEntry.setIndexNames(*cvaIfEMCfgEntry.getIndexNames())
cvaIfFXOCfgEntry.registerAugmentions(
    ("CISCO-VOICE-ANALOG-IF-MIB",
     "cvaIfFXOStatusEntry")
)
cvaIfFXOStatusEntry.setIndexNames(*cvaIfFXOCfgEntry.getIndexNames())
cvaIfFXOCfgEntry.registerAugmentions(
    ("CISCO-VOICE-ANALOG-IF-MIB",
     "cvaIfFXOTimingEntry")
)
cvaIfFXOTimingEntry.setIndexNames(*cvaIfFXOCfgEntry.getIndexNames())
cvaIfFXSCfgEntry.registerAugmentions(
    ("CISCO-VOICE-ANALOG-IF-MIB",
     "cvaIfFXSStatusEntry")
)
cvaIfFXSStatusEntry.setIndexNames(*cvaIfFXSCfgEntry.getIndexNames())
cvaIfFXSCfgEntry.registerAugmentions(
    ("CISCO-VOICE-ANALOG-IF-MIB",
     "cvaIfFXSTimingEntry")
)
cvaIfFXSTimingEntry.setIndexNames(*cvaIfFXSCfgEntry.getIndexNames())

# Managed Objects groups

cvaIfGeneralGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 62, 3, 2, 1)
)
cvaIfGeneralGroup.setObjects(
      *(("CISCO-VOICE-ANALOG-IF-MIB", "cvaIfCfgIntegratedDSP"),
        ("CISCO-VOICE-ANALOG-IF-MIB", "cvaIfCfgImpedance"),
        ("CISCO-VOICE-ANALOG-IF-MIB", "cvaIfStatusInfoType"),
        ("CISCO-VOICE-ANALOG-IF-MIB", "cvaIfMaintenanceMode"),
        ("CISCO-VOICE-ANALOG-IF-MIB", "cvaIfStatusSignalErrors"))
)
if mibBuilder.loadTexts:
    cvaIfGeneralGroup.setStatus("current")
if mibBuilder.loadTexts:
    cvaIfGeneralGroup.setDescription("The collection of objects providing general information about the Cisco Analog Voice interfaces.")

cvaIfEMGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 62, 3, 2, 2)
)
cvaIfEMGroup.setObjects(
      *(("CISCO-VOICE-ANALOG-IF-MIB", "cvaIfEMInSeizureActive"),
        ("CISCO-VOICE-ANALOG-IF-MIB", "cvaIfEMOutSeizureActive"),
        ("CISCO-VOICE-ANALOG-IF-MIB", "cvaIfEMCfgSignalType"),
        ("CISCO-VOICE-ANALOG-IF-MIB", "cvaIfEMCfgOperation"),
        ("CISCO-VOICE-ANALOG-IF-MIB", "cvaIfEMCfgType"),
        ("CISCO-VOICE-ANALOG-IF-MIB", "cvaIfEMCfgDialType"),
        ("CISCO-VOICE-ANALOG-IF-MIB", "cvaIfEMTimingDigitDuration"),
        ("CISCO-VOICE-ANALOG-IF-MIB", "cvaIfEMTimingInterDigitDuration"),
        ("CISCO-VOICE-ANALOG-IF-MIB", "cvaIfEMTimingPulseRate"),
        ("CISCO-VOICE-ANALOG-IF-MIB", "cvaIfEMTimingPulseInterDigitDuration"),
        ("CISCO-VOICE-ANALOG-IF-MIB", "cvaIfEMTimingClearWaitDuration"),
        ("CISCO-VOICE-ANALOG-IF-MIB", "cvaIfEMTimingMaxWinkWaitDuration"),
        ("CISCO-VOICE-ANALOG-IF-MIB", "cvaIfEMTimingMaxWinkDuration"),
        ("CISCO-VOICE-ANALOG-IF-MIB", "cvaIfEMTimingDelayStart"),
        ("CISCO-VOICE-ANALOG-IF-MIB", "cvaIfEMTimingMaxDelayDuration"),
        ("CISCO-VOICE-ANALOG-IF-MIB", "cvaIfEMTimingMinDelayPulseWidth"))
)
if mibBuilder.loadTexts:
    cvaIfEMGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    cvaIfEMGroup.setDescription("The collection of objects providing information about the Cisco E&M trunk interface.")

cvaIfFXOGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 62, 3, 2, 3)
)
cvaIfFXOGroup.setObjects(
      *(("CISCO-VOICE-ANALOG-IF-MIB", "cvaIfFXOHookStatus"),
        ("CISCO-VOICE-ANALOG-IF-MIB", "cvaIfFXORingDetect"),
        ("CISCO-VOICE-ANALOG-IF-MIB", "cvaIfFXORingGround"),
        ("CISCO-VOICE-ANALOG-IF-MIB", "cvaIfFXOTipGround"),
        ("CISCO-VOICE-ANALOG-IF-MIB", "cvaIfFXOCfgSignalType"),
        ("CISCO-VOICE-ANALOG-IF-MIB", "cvaIfFXOCfgNumberRings"),
        ("CISCO-VOICE-ANALOG-IF-MIB", "cvaIfFXOCfgSupDisconnect"),
        ("CISCO-VOICE-ANALOG-IF-MIB", "cvaIfFXOCfgDialType"),
        ("CISCO-VOICE-ANALOG-IF-MIB", "cvaIfFXOTimingDigitDuration"),
        ("CISCO-VOICE-ANALOG-IF-MIB", "cvaIfFXOTimingInterDigitDuration"),
        ("CISCO-VOICE-ANALOG-IF-MIB", "cvaIfFXOTimingPulseRate"),
        ("CISCO-VOICE-ANALOG-IF-MIB", "cvaIfFXOTimingPulseInterDigitDuration"))
)
if mibBuilder.loadTexts:
    cvaIfFXOGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    cvaIfFXOGroup.setDescription("The collection of objects providing information about the Cisco FXO interface.")

cvaIfFXSGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 62, 3, 2, 4)
)
cvaIfFXSGroup.setObjects(
      *(("CISCO-VOICE-ANALOG-IF-MIB", "cvaIfFXSHookStatus"),
        ("CISCO-VOICE-ANALOG-IF-MIB", "cvaIfFXSRingActive"),
        ("CISCO-VOICE-ANALOG-IF-MIB", "cvaIfFXSRingGround"),
        ("CISCO-VOICE-ANALOG-IF-MIB", "cvaIfFXSTipGround"),
        ("CISCO-VOICE-ANALOG-IF-MIB", "cvaIfFXSCfgSignalType"),
        ("CISCO-VOICE-ANALOG-IF-MIB", "cvaIfFXSRingFrequency"),
        ("CISCO-VOICE-ANALOG-IF-MIB", "cvaIfFXSTimingDigitDuration"),
        ("CISCO-VOICE-ANALOG-IF-MIB", "cvaIfFXSTimingInterDigitDuration"))
)
if mibBuilder.loadTexts:
    cvaIfFXSGroup.setStatus("current")
if mibBuilder.loadTexts:
    cvaIfFXSGroup.setDescription("The collection of objects providing information about the Cisco FXS interface.")

cvaIfFXOGroup2 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 62, 3, 2, 5)
)
cvaIfFXOGroup2.setObjects(
      *(("CISCO-VOICE-ANALOG-IF-MIB", "cvaIfFXOHookStatus"),
        ("CISCO-VOICE-ANALOG-IF-MIB", "cvaIfFXORingDetect"),
        ("CISCO-VOICE-ANALOG-IF-MIB", "cvaIfFXORingGround"),
        ("CISCO-VOICE-ANALOG-IF-MIB", "cvaIfFXOTipGround"),
        ("CISCO-VOICE-ANALOG-IF-MIB", "cvaIfFXOCfgSignalType"),
        ("CISCO-VOICE-ANALOG-IF-MIB", "cvaIfFXOCfgNumberRings"),
        ("CISCO-VOICE-ANALOG-IF-MIB", "cvaIfFXOCfgSupDisconnect2"),
        ("CISCO-VOICE-ANALOG-IF-MIB", "cvaIfFXOCfgDialType"),
        ("CISCO-VOICE-ANALOG-IF-MIB", "cvaIfFXOTimingDigitDuration"),
        ("CISCO-VOICE-ANALOG-IF-MIB", "cvaIfFXOTimingInterDigitDuration"),
        ("CISCO-VOICE-ANALOG-IF-MIB", "cvaIfFXOTimingPulseRate"),
        ("CISCO-VOICE-ANALOG-IF-MIB", "cvaIfFXOTimingPulseInterDigitDuration"))
)
if mibBuilder.loadTexts:
    cvaIfFXOGroup2.setStatus("current")
if mibBuilder.loadTexts:
    cvaIfFXOGroup2.setDescription("The collection of objects providing information about the Cisco FXO interface.")

cvaIfEMGroupRev1 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 62, 3, 2, 6)
)
cvaIfEMGroupRev1.setObjects(
      *(("CISCO-VOICE-ANALOG-IF-MIB", "cvaIfEMInSeizureActive"),
        ("CISCO-VOICE-ANALOG-IF-MIB", "cvaIfEMOutSeizureActive"),
        ("CISCO-VOICE-ANALOG-IF-MIB", "cvaIfEMCfgSignalType"),
        ("CISCO-VOICE-ANALOG-IF-MIB", "cvaIfEMCfgOperation"),
        ("CISCO-VOICE-ANALOG-IF-MIB", "cvaIfEMCfgType"),
        ("CISCO-VOICE-ANALOG-IF-MIB", "cvaIfEMCfgDialType"),
        ("CISCO-VOICE-ANALOG-IF-MIB", "cvaIfEMTimingDigitDuration"),
        ("CISCO-VOICE-ANALOG-IF-MIB", "cvaIfEMTimingInterDigitDuration"),
        ("CISCO-VOICE-ANALOG-IF-MIB", "cvaIfEMTimingPulseRate"),
        ("CISCO-VOICE-ANALOG-IF-MIB", "cvaIfEMTimingPulseInterDigitDuration"),
        ("CISCO-VOICE-ANALOG-IF-MIB", "cvaIfEMTimingClearWaitDuration"),
        ("CISCO-VOICE-ANALOG-IF-MIB", "cvaIfEMTimingMaxWinkWaitDuration"),
        ("CISCO-VOICE-ANALOG-IF-MIB", "cvaIfEMTimingMaxWinkDuration"),
        ("CISCO-VOICE-ANALOG-IF-MIB", "cvaIfEMTimingDelayStart"),
        ("CISCO-VOICE-ANALOG-IF-MIB", "cvaIfEMTimingMaxDelayDuration"),
        ("CISCO-VOICE-ANALOG-IF-MIB", "cvaIfEMTimingMinDelayPulseWidth"),
        ("CISCO-VOICE-ANALOG-IF-MIB", "cvaIfEMCfgLmrMCap"),
        ("CISCO-VOICE-ANALOG-IF-MIB", "cvaIfEMCfgLmrECap"),
        ("CISCO-VOICE-ANALOG-IF-MIB", "cvaIfEMTimingVoiceHangover"),
        ("CISCO-VOICE-ANALOG-IF-MIB", "cvaIfEMTimeoutLmrTeardown"))
)
if mibBuilder.loadTexts:
    cvaIfEMGroupRev1.setStatus("deprecated")
if mibBuilder.loadTexts:
    cvaIfEMGroupRev1.setDescription("The collection of objects providing information about the Cisco E&M trunk interface.")

cvaIfEMGroupRev2 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 62, 3, 2, 7)
)
cvaIfEMGroupRev2.setObjects(
      *(("CISCO-VOICE-ANALOG-IF-MIB", "cvaIfEMInSeizureActive"),
        ("CISCO-VOICE-ANALOG-IF-MIB", "cvaIfEMOutSeizureActive"),
        ("CISCO-VOICE-ANALOG-IF-MIB", "cvaIfEMCfgSignalType"),
        ("CISCO-VOICE-ANALOG-IF-MIB", "cvaIfEMCfgOperation"),
        ("CISCO-VOICE-ANALOG-IF-MIB", "cvaIfEMCfgType"),
        ("CISCO-VOICE-ANALOG-IF-MIB", "cvaIfEMCfgDialType"),
        ("CISCO-VOICE-ANALOG-IF-MIB", "cvaIfEMTimingDigitDuration"),
        ("CISCO-VOICE-ANALOG-IF-MIB", "cvaIfEMTimingInterDigitDuration"),
        ("CISCO-VOICE-ANALOG-IF-MIB", "cvaIfEMTimingPulseRate"),
        ("CISCO-VOICE-ANALOG-IF-MIB", "cvaIfEMTimingPulseInterDigitDuration"),
        ("CISCO-VOICE-ANALOG-IF-MIB", "cvaIfEMTimingClearWaitDuration"),
        ("CISCO-VOICE-ANALOG-IF-MIB", "cvaIfEMTimingMaxWinkWaitDuration"),
        ("CISCO-VOICE-ANALOG-IF-MIB", "cvaIfEMTimingMaxWinkDuration"),
        ("CISCO-VOICE-ANALOG-IF-MIB", "cvaIfEMTimingDelayStart"),
        ("CISCO-VOICE-ANALOG-IF-MIB", "cvaIfEMTimingMaxDelayDuration"),
        ("CISCO-VOICE-ANALOG-IF-MIB", "cvaIfEMTimingMinDelayPulseWidth"),
        ("CISCO-VOICE-ANALOG-IF-MIB", "cvaIfEMCfgLmrMCap"),
        ("CISCO-VOICE-ANALOG-IF-MIB", "cvaIfEMCfgLmrECap"),
        ("CISCO-VOICE-ANALOG-IF-MIB", "cvaIfEMTimingVoiceHangover"),
        ("CISCO-VOICE-ANALOG-IF-MIB", "cvaIfEMTimeoutLmrTeardown"),
        ("CISCO-VOICE-ANALOG-IF-MIB", "cvaIfEMCfgAutoGainControl"),
        ("CISCO-VOICE-ANALOG-IF-MIB", "cvaIfEMTimeoutPttXmt"),
        ("CISCO-VOICE-ANALOG-IF-MIB", "cvaIfEMTimeoutPttRcv"),
        ("CISCO-VOICE-ANALOG-IF-MIB", "cvaIfEMTimingDelayVoice"))
)
if mibBuilder.loadTexts:
    cvaIfEMGroupRev2.setStatus("current")
if mibBuilder.loadTexts:
    cvaIfEMGroupRev2.setDescription("The collection of objects providing information about the Cisco E&M trunk interface.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

cvaIfMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 62, 3, 1, 1)
)
cvaIfMIBCompliance.setObjects(
      *(("CISCO-VOICE-ANALOG-IF-MIB", "cvaIfGeneralGroup"),
        ("CISCO-VOICE-ANALOG-IF-MIB", "cvaIfEMGroup"),
        ("CISCO-VOICE-ANALOG-IF-MIB", "cvaIfFXOGroup"),
        ("CISCO-VOICE-ANALOG-IF-MIB", "cvaIfFXSGroup"))
)
if mibBuilder.loadTexts:
    cvaIfMIBCompliance.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    cvaIfMIBCompliance.setDescription("The compliance statement for entities which implement the Cisco Analog Voice interface MIB")

cvaIfMIBCompliance2 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 62, 3, 1, 2)
)
cvaIfMIBCompliance2.setObjects(
      *(("CISCO-VOICE-ANALOG-IF-MIB", "cvaIfGeneralGroup"),
        ("CISCO-VOICE-ANALOG-IF-MIB", "cvaIfEMGroupRev1"),
        ("CISCO-VOICE-ANALOG-IF-MIB", "cvaIfFXOGroup2"),
        ("CISCO-VOICE-ANALOG-IF-MIB", "cvaIfFXSGroup"))
)
if mibBuilder.loadTexts:
    cvaIfMIBCompliance2.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    cvaIfMIBCompliance2.setDescription("The compliance statement for entities which implement the Cisco Analog Voice interface MIB")

cvaIfMIBCompliance3 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 62, 3, 1, 3)
)
cvaIfMIBCompliance3.setObjects(
      *(("CISCO-VOICE-ANALOG-IF-MIB", "cvaIfGeneralGroup"),
        ("CISCO-VOICE-ANALOG-IF-MIB", "cvaIfEMGroupRev2"),
        ("CISCO-VOICE-ANALOG-IF-MIB", "cvaIfFXOGroup2"),
        ("CISCO-VOICE-ANALOG-IF-MIB", "cvaIfFXSGroup"))
)
if mibBuilder.loadTexts:
    cvaIfMIBCompliance3.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cvaIfMIBCompliance3.setDescription("The compliance statement for entities which implement the Cisco Analog Voice interface MIB")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-VOICE-ANALOG-IF-MIB",
    **{"InterfaceDialType": InterfaceDialType,
       "ciscoVoiceAnalogIfMIB": ciscoVoiceAnalogIfMIB,
       "cvaIfObjects": cvaIfObjects,
       "cvaIfGeneralObjects": cvaIfGeneralObjects,
       "cvaIfCfgTable": cvaIfCfgTable,
       "cvaIfCfgEntry": cvaIfCfgEntry,
       "cvaIfCfgImpedance": cvaIfCfgImpedance,
       "cvaIfCfgIntegratedDSP": cvaIfCfgIntegratedDSP,
       "cvaIfStatusTable": cvaIfStatusTable,
       "cvaIfStatusEntry": cvaIfStatusEntry,
       "cvaIfStatusInfoType": cvaIfStatusInfoType,
       "cvaIfMaintenanceMode": cvaIfMaintenanceMode,
       "cvaIfStatusSignalErrors": cvaIfStatusSignalErrors,
       "cvaIfEMObjects": cvaIfEMObjects,
       "cvaIfEMCfgTable": cvaIfEMCfgTable,
       "cvaIfEMCfgEntry": cvaIfEMCfgEntry,
       "cvaIfEMCfgSignalType": cvaIfEMCfgSignalType,
       "cvaIfEMCfgOperation": cvaIfEMCfgOperation,
       "cvaIfEMCfgType": cvaIfEMCfgType,
       "cvaIfEMCfgDialType": cvaIfEMCfgDialType,
       "cvaIfEMCfgLmrMCap": cvaIfEMCfgLmrMCap,
       "cvaIfEMCfgLmrECap": cvaIfEMCfgLmrECap,
       "cvaIfEMCfgAutoGainControl": cvaIfEMCfgAutoGainControl,
       "cvaIfEMStatusTable": cvaIfEMStatusTable,
       "cvaIfEMStatusEntry": cvaIfEMStatusEntry,
       "cvaIfEMInSeizureActive": cvaIfEMInSeizureActive,
       "cvaIfEMOutSeizureActive": cvaIfEMOutSeizureActive,
       "cvaIfEMTimingTable": cvaIfEMTimingTable,
       "cvaIfEMTimingEntry": cvaIfEMTimingEntry,
       "cvaIfEMTimingDigitDuration": cvaIfEMTimingDigitDuration,
       "cvaIfEMTimingInterDigitDuration": cvaIfEMTimingInterDigitDuration,
       "cvaIfEMTimingPulseRate": cvaIfEMTimingPulseRate,
       "cvaIfEMTimingPulseInterDigitDuration": cvaIfEMTimingPulseInterDigitDuration,
       "cvaIfEMTimingClearWaitDuration": cvaIfEMTimingClearWaitDuration,
       "cvaIfEMTimingMaxWinkWaitDuration": cvaIfEMTimingMaxWinkWaitDuration,
       "cvaIfEMTimingMaxWinkDuration": cvaIfEMTimingMaxWinkDuration,
       "cvaIfEMTimingDelayStart": cvaIfEMTimingDelayStart,
       "cvaIfEMTimingMaxDelayDuration": cvaIfEMTimingMaxDelayDuration,
       "cvaIfEMTimingMinDelayPulseWidth": cvaIfEMTimingMinDelayPulseWidth,
       "cvaIfEMTimingVoiceHangover": cvaIfEMTimingVoiceHangover,
       "cvaIfEMTimeoutLmrTeardown": cvaIfEMTimeoutLmrTeardown,
       "cvaIfEMTimeoutPttXmt": cvaIfEMTimeoutPttXmt,
       "cvaIfEMTimeoutPttRcv": cvaIfEMTimeoutPttRcv,
       "cvaIfEMTimingDelayVoice": cvaIfEMTimingDelayVoice,
       "cvaIfFXOObjects": cvaIfFXOObjects,
       "cvaIfFXOCfgTable": cvaIfFXOCfgTable,
       "cvaIfFXOCfgEntry": cvaIfFXOCfgEntry,
       "cvaIfFXOCfgSignalType": cvaIfFXOCfgSignalType,
       "cvaIfFXOCfgNumberRings": cvaIfFXOCfgNumberRings,
       "cvaIfFXOCfgSupDisconnect": cvaIfFXOCfgSupDisconnect,
       "cvaIfFXOCfgDialType": cvaIfFXOCfgDialType,
       "cvaIfFXOCfgSupDisconnect2": cvaIfFXOCfgSupDisconnect2,
       "cvaIfFXOStatusTable": cvaIfFXOStatusTable,
       "cvaIfFXOStatusEntry": cvaIfFXOStatusEntry,
       "cvaIfFXOHookStatus": cvaIfFXOHookStatus,
       "cvaIfFXORingDetect": cvaIfFXORingDetect,
       "cvaIfFXORingGround": cvaIfFXORingGround,
       "cvaIfFXOTipGround": cvaIfFXOTipGround,
       "cvaIfFXOTimingTable": cvaIfFXOTimingTable,
       "cvaIfFXOTimingEntry": cvaIfFXOTimingEntry,
       "cvaIfFXOTimingDigitDuration": cvaIfFXOTimingDigitDuration,
       "cvaIfFXOTimingInterDigitDuration": cvaIfFXOTimingInterDigitDuration,
       "cvaIfFXOTimingPulseRate": cvaIfFXOTimingPulseRate,
       "cvaIfFXOTimingPulseInterDigitDuration": cvaIfFXOTimingPulseInterDigitDuration,
       "cvaIfFXSObjects": cvaIfFXSObjects,
       "cvaIfFXSCfgTable": cvaIfFXSCfgTable,
       "cvaIfFXSCfgEntry": cvaIfFXSCfgEntry,
       "cvaIfFXSCfgSignalType": cvaIfFXSCfgSignalType,
       "cvaIfFXSRingFrequency": cvaIfFXSRingFrequency,
       "cvaIfFXSStatusTable": cvaIfFXSStatusTable,
       "cvaIfFXSStatusEntry": cvaIfFXSStatusEntry,
       "cvaIfFXSHookStatus": cvaIfFXSHookStatus,
       "cvaIfFXSRingActive": cvaIfFXSRingActive,
       "cvaIfFXSRingGround": cvaIfFXSRingGround,
       "cvaIfFXSTipGround": cvaIfFXSTipGround,
       "cvaIfFXSTimingTable": cvaIfFXSTimingTable,
       "cvaIfFXSTimingEntry": cvaIfFXSTimingEntry,
       "cvaIfFXSTimingDigitDuration": cvaIfFXSTimingDigitDuration,
       "cvaIfFXSTimingInterDigitDuration": cvaIfFXSTimingInterDigitDuration,
       "cvaIfMIBConformance": cvaIfMIBConformance,
       "cvaIfMIBCompliances": cvaIfMIBCompliances,
       "cvaIfMIBCompliance": cvaIfMIBCompliance,
       "cvaIfMIBCompliance2": cvaIfMIBCompliance2,
       "cvaIfMIBCompliance3": cvaIfMIBCompliance3,
       "cvaIfMIBGroups": cvaIfMIBGroups,
       "cvaIfGeneralGroup": cvaIfGeneralGroup,
       "cvaIfEMGroup": cvaIfEMGroup,
       "cvaIfFXOGroup": cvaIfFXOGroup,
       "cvaIfFXSGroup": cvaIfFXSGroup,
       "cvaIfFXOGroup2": cvaIfFXOGroup2,
       "cvaIfEMGroupRev1": cvaIfEMGroupRev1,
       "cvaIfEMGroupRev2": cvaIfEMGroupRev2}
)
